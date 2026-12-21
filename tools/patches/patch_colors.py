"""20 swatches in every color list (Dec 22, 2026), in rainbow order."""
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
a=s.index("  var SWATCHES = [["); b=s.index("  var COLOR_NAMES = [[",0) if False else s.index("\n",s.index("  var PKG_SWATCHES = "))+1
s=s[:a]+"""  var SWATCHES = [['White', '#F4F4F2'], ['Cream', '#F7E3BF'], ['Grey', '#8C8C94'], ['Black', '#2A2A2E'], ['Chocolate', '#6B4430'], ['Caramel', '#C98A4B'],
    ['Red', '#E5484D'], ['Tangerine', '#FF9147'], ['Peach', '#FFB59E'], ['Butter', '#FFD45C'], ['Lime', '#A6D93B'], ['Leaf', '#3BAA5C'], ['Mint', '#64D6B3'], ['Teal', '#12908A'],
    ['Sky', '#6EC6FF'], ['Royal Blue', '#2F62DB'], ['Navy', '#22345E'], ['Grape', '#7A4CC9'], ['Lilac', '#B79CFF'], ['Bubblegum', '#FF6FAE']];
  var PKG_SWATCHES = SWATCHES;   // packaging uses the same list
  var START_BOX = ['Bubblegum', 'Sky', 'Mint', 'Leaf', 'Butter', 'Lilac', 'Tangerine'];   // random starting box colors unless Admin picks others
"""+s[b:]
rep("(s[0] !== 'Black' && s[0] !== 'Grey' && s[0] !== 'White')","START_BOX.indexOf(s[0]) >= 0")
rep("SWATCHES.filter(function (s) { return s[0] !== 'Black' && s[0] !== 'Grey' && s[0] !== 'White'; });","SWATCHES.filter(function (s) { return START_BOX.indexOf(s[0]) >= 0; });")
rep("light = ['#F4F4F2', '#FFD45C', '#64D6B3', '#6EC6FF']","light = ['#F4F4F2', '#FFD45C', '#64D6B3', '#6EC6FF', '#F7E3BF', '#FFB59E', '#A6D93B']")
rep("setColor(g, sw[1]); renderColors(); colorPop(e, sw[1], g);","setColor(g, sw[1]); renderColors(); updateHints(); colorPop(e, sw[1], g);")   # the section title shows the new color right away
rep("ci.addEventListener('change', renderColors);","ci.addEventListener('change', function () { renderColors(); updateHints(); });")
open(p,'w',encoding='utf-8').write(s)
