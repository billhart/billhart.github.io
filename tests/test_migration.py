import sys, unittest, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from migrate_all import sql_values, read_sql
class SQLTests(unittest.TestCase):
    def test_mysql_escaped_literals(self):
        text = r"(1,'a,b; c','can\'t','line\nnext',NULL),(2,'a\\b','it''s','é',-1)"
        self.assertEqual(list(sql_values(text)),[[1,'a,b; c',"can't",'line\nnext',None],[2,'a\\b',"it's",'é',-1]])
    def test_schema_and_extended_insert(self):
        sql = "CREATE TABLE `db`.`node` (\n `nid` int,\n `title` text\n) ENGINE=MyISAM;\nINSERT INTO `db`.`node` VALUES (1,'First'),\n(2,'Second');\n"
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'test.sql'; p.write_text(sql)
            self.assertEqual(read_sql(p)['node'],[{'nid':1,'title':'First'},{'nid':2,'title':'Second'}])
if __name__ == '__main__': unittest.main()

class MigrationSafetyTests(unittest.TestCase):
    def test_duplicate_titles_drafts_and_edited_files(self):
        import argparse, contextlib, io, json
        from migrate_all import migrate
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); export=root/'publii'; export.mkdir(); media=root/'media';media.mkdir()
            sql=root/'source.sql'
            sql.write_text("CREATE TABLE `node` (\n `nid` int,\n `title` text,\n `status` int,\n `created` int,\n `changed` int,\n `body` text\n) ENGINE=MyISAM;\nINSERT INTO `node` VALUES (1,'Same',1,0,0,'First'),(2,'Same',1,0,0,'Second'),(3,'Draft',0,0,0,'Private');\n")
            args=argparse.Namespace(output=root/'out',publii=export,sql=sql,media=[media],vimeo=None)
            with contextlib.redirect_stdout(io.StringIO()):migrate(args)
            folder=root/'out/src/content/works'
            self.assertEqual(sorted(f.name for f in folder.glob('*.md')),['same-2.md','same.md'])
            original=(folder/'same.md').read_text(); edited=original+'\nPersonal correction\n';(folder/'same.md').write_text(edited)
            with contextlib.redirect_stdout(io.StringIO()):migrate(args)
            self.assertEqual((folder/'same.md').read_text(),edited)
            report=json.loads((root/'out/migration-report.json').read_text())
            self.assertEqual(report['conflicts'],['same.md'])
            self.assertEqual(report['skipped_unpublished'],[3])
