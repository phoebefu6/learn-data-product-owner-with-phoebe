const M=require("../assets/fit-live.js"),fs=require("fs"),o={};
M.data.rungs.forEach(r=>{o[r.id]=M.evaluate(r.design,!!r.yes,false);o[r.id+"+same"]=M.evaluate(r.design,!!r.yes,true)});
fs.writeFileSync(__dirname+"/canon-node.json",JSON.stringify(o,null,1));
