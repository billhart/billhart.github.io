import archiveVideos from '../../video-map.json' with { type: 'json' };

const r2Origin = 'https://media.billh.art';
export const r2VideoUrl = localPath => new URL(localPath, r2Origin).href;
export const archiveVideoSrc = localPath => import.meta.env.BILLH_PAGES_BUILD ? r2VideoUrl(localPath) : localPath;
export { archiveVideos };
