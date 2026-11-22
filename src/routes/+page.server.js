import { findWork } from '#lib/server/content.js';
export function load() { return { work: findWork('front-page') }; }
