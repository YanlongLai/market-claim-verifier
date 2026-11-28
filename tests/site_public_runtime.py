"""Public fixtures and the offline DOM runner shared by site runtime tests."""
from test_site_stamps_runtime import run_check as run_scene_check


def run_check(script, **config):
    config.setdefault("page", "docs/site/index.html")
    run_scene_check(PUBLIC_FIXTURES + script, **config)


PUBLIC_FIXTURES = r"""
// Shared endpoint fixture; every test exercises the shipped provider shape.
const budgetFixture = (legacy = {}) => {
  const status = legacy.status || 'ready', limit = legacy.daily_limit_usd ?? 3;
  const remaining = legacy.daily_remaining_usd ?? limit;
  const row = {daily_limit:limit,daily_spent:legacy.daily_spent_usd ?? limit-remaining,daily_remaining:remaining,
    lifetime_limit:20,lifetime_spent:0,lifetime_remaining:20,status};
  return {day:'2026-11-03',resets_at:'2099-11-04T00:00:00Z',...legacy,
    providers:legacy.providers || Object.fromEntries(['baseten','fireworks','meta'].map(id=>[id,{...row}]))};
};
const publicFixture = url => {
  if(url==='/examples/manifest.json' || url==='/data/examples/index.json')return {ok:true,json:async()=>JSON.parse(readFileSync(root+'/docs/examples/manifest.json','utf8'))};
  if(/^\/examples\/[a-z-]+\.txt$/.test(url))return {ok:true,text:async()=>readFileSync(root+'/docs'+url,'utf8')};
  if(/^\/data\/examples\/[a-z-]+\.json$/.test(url))return {ok:false,status:404};
  if(url.startsWith('/api/progress/'))return {ok:true,json:async()=>({lines:[],done:true,next:0})};
  if(url==='/api/history?limit=50')return {ok:true,json:async()=>({rows:[]})};
  return null;
};
"""
