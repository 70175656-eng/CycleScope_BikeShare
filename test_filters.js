// Small browser-independent tests for filter rules (run with Node.js).
const fs = require('fs');
const vm = require('vm');
const sandbox = {window:{}, document:{getElementById:()=>({value:'',selectedOptions:[],options:[],add:()=>{}})}};
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(require('path').join(__dirname, '../assets/js/filters.js'),'utf8'),sandbox);
const {filterRows}=sandbox.window.BikeFilters;
const rows=[
 {cnt:10,season:1,weathersit:1,dteday:'2011-01-01',workingday:0},
 {cnt:50,season:2,weathersit:2,dteday:'2011-06-01',workingday:1},
 {cnt:100,season:3,weathersit:1,dteday:'2012-06-01',workingday:1}
];
const base={search:'',season:'',weather:[],min:0,max:Infinity,start:'',end:'',working:''};
if(filterRows(rows,{...base,season:'2'}).length!==1) throw Error('season filter failed');
if(filterRows(rows,{...base,weather:['1']}).length!==2) throw Error('weather filter failed');
if(filterRows(rows,{...base,min:40,max:60}).length!==1) throw Error('numeric range filter failed');
if(filterRows(rows,{...base,start:'2012-01-01'}).length!==1) throw Error('date filter failed');
if(filterRows(rows,{...base,working:'1'}).length!==2) throw Error('working day filter failed');
if(filterRows(rows,{...base,search:'2011-06'}).length!==1) throw Error('search filter failed');
console.log('All six filter logic checks passed.');
