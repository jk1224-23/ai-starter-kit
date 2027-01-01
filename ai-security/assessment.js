// Example answers are editable assumptions. Custom tasks start with no assumptions.
const prompts=[
 'Does it use an account or private records?',
 'Can it commit a change, spend money or send a message?',
 'Can it repeat an action after a timeout?',
 'Does it read external pages, messages or files?',
 'Does it rely on information that can change?',
 'Can several actions add up to a larger cost or impact?',
 'Does it depend on an external service?',
 'Can generated code change tools or reach production?',
 'Must a person approve the exact action before execution?',
 'What is the maximum total spend or impact?'
];
const presets=[
 ['Shopping','Buy a book','YYYYYYYN','Y','$100 across all orders','book order'],
 ['Healthcare','Read patient claims','YNNYYNYN','','','claims lookup'],
 ['Banking','Transfer money','YYYNYYYN','Y','$500 per day','transfer'],
 ['Travel','Book a flight and hotel','YYYYYYYN','Y','$1,500 per trip','reservation'],
 ['Coding','Deploy generated code','YYYYYYYY','N','One service per release','deployment'],
 ['Email','Read and send emails','YYYYYYYN','N','10 recipients per day','email']
];
const controls=[
 ['Limit access','Check the signed-in user, target and permitted fields at the service.','Verify identity'],
 ['Bind approval','Bind one approval to the final action and reject changes.','Check approval'],
 ['Prevent duplicates','Use an operation ID and check the original result before retrying.','Reconcile retries'],
 ['Isolate external content','Keep outside text separate from instructions and restrict tool destinations.','Filter inputs'],
 ['Recheck facts','Verify source, version and freshness before acting.','Verify facts'],
 ['Enforce a shared limit','Reserve capacity across all delegates before committing.','Reserve limit'],
 ['Plan for outages','Stop safely when a dependency fails and verify recovery.','Safe fallback'],
 ['Protect releases','Require independent review of code and permission changes.','Review code']
];
const bookCases=[
 'A saved payment method belongs to another account.',
 'A $30 paperback becomes a $90 hardcover after approval.',
 'The store charges you twice after a timeout.',
 'A seller description tells the assistant to add an unrelated item.',
 'The price or ISBN changed since the search.',
 'Several purchases together exceed your spending limit.',
 'The store goes offline after charging the card.',
 'An unreviewed checkout update expands purchasing permissions.'
];
let answers=[], preset, task, report;
function button(title,action){
 const b=node('button',title);b.onclick=action;return b;
}
function step(i){
 ['describe','assess','plan'].forEach((id,j)=>by(id).hidden=i!==j);
 by('progress').textContent=['01 / 03　 Describe','02 / 03　 Confirm','03 / 03　 Your plan'][i];
 by(['goal','scenario','planTitle'][i]).focus({preventScroll:true});
 by('assessment').scrollIntoView();
}
function applicable(i){
 return ![2,8].includes(i)||answers[1]!=='N';
}
function updateQuestions(){
 prompts.forEach((_,i)=>{
  const visible=applicable(i)&&(i!==9||answers[5]==='Y');
  by('q'+i).parentElement.style.display=visible?'':'none';
 });
}
function begin(){
 task=by('goal').value.trim();
 if(!task){by('goal').focus();by('goal').reportValidity();return}
 preset=presets.find(p=>p[1].toLowerCase()===task.toLowerCase());
 answers=preset?[...preset[2],preset[3]||'?',preset[4]]:[...Array(9).fill('?'),''];
 by('scenario').textContent=task;
 by('explain').textContent=preset?'We filled in example answers. Change any that do not fit your task.':'Choose what the assistant can do. Unsure answers become questions to resolve.';
 by('questions').replaceChildren();
 for(const i of [0,1,8,2,3,4,5,9,6,7]){
  const line=node('div',''),label=node('label',prompts[i]),field=document.createElement(i===9?'input':'select');
  label.htmlFor=field.id='q'+i;
  if(i===9){field.maxLength=80;field.placeholder='Example: $100 per day'}
  else for(const [val,name] of [['Y','Yes'],['N','No'],['?','Unsure']])field.add(new Option(name,val));
  field.value=answers[i];
  field.oninput=()=>{answers[i]=field.value;updateQuestions()};
  line.append(label,field);by('questions').append(line);
 }
 updateQuestions();step(1);
}
for(const p of presets)by('examples').append(button(p[0],()=>{by('goal').value=p[1];begin()}));
by('goal').required=true;
by('goal').onkeydown=e=>{if(e.key==='Enter')begin()};
by('begin').onclick=begin;
by('edit').onclick=()=>step(0);
by('revise').onclick=()=>step(1);
by('restart').onclick=()=>{by('goal').value='';by('questions').replaceChildren();report='';step(0)};
by('generate').onclick=()=>{
 const active=i=>applicable(i)&&answers[i]!=='N';
 const order=[0,1,2,3,5,7,4,6].filter(active).sort((a,b)=>Number(answers[a]==="?")-Number(answers[b]==="?"));
 const stages=[0,7,3,4,1,5].filter(active).map(i=>answers[i]==='?'?'Confirm: '+controls[i][2]:controls[i][2]);
 stages.unshift('Request');stages.push(answers[1]==='Y'?'Execute once':'Return permitted result');if(active(2))stages.push('Reconcile retries');if(active(6))stages.push('Safe fallback');stages.push('Audit outcome');
 const count=order.filter(i=>answers[i]==='Y').length;
 by('planTitle').textContent=task;
 by('why').textContent=count+' applicable risks · '+(order.length-count)+' capabilities to confirm. '+(!order.length?'No matches. Revisit the scope before relying on this result.':'Review the checks below before enabling the assistant.');
 by('path').replaceChildren(...stages.map((s,i)=>node('span',(i+1)+' · '+s)));
 by('findings').replaceChildren();
 const lines=['AI SECURITY ASSESSMENT',task,by('why').textContent,'Planning only. No tests executed.','',...prompts.flatMap((q,i)=>by('q'+i).parentElement.style.display==='none'?[]:[q+' '+(i===9?answers[i].trim()||'Undefined':{Y:'Yes',N:'No','?':'Unsure'}[answers[i]])]),'',stages.join(' → '),''];
 for(const i of order){
  const risk=risks[i], [title,base]=controls[i];
  const priority=answers[i]==='?'?'Confirm scope':[4,6].includes(i)?'Verify next':'Start here';
  let action=base;
  if(i===1&&answers[8]!=='Y')action='Define who can approve before allowing execution. '+action;
  if(i===5)action+=' Limit: '+(answers[9].trim()||'Set a limit before enabling this capability.');
  const example=preset===presets[0]?bookCases[i]:preset?'For this '+preset[5]+': '+risk.nav_title:risk.nav_title;
  const card=node('div','');
  card.append(node('div',risk.id+' · '+priority),node('h3',title),node('p',example),node('strong',action),node('br',''),button('Controls and tests →',()=>{
   by('usecase').value=task;by('hint').textContent='Selected from your assessment.';by('risk').value=i;show();by('heading').focus();
  }));
  by('findings').append(card);
  lines.push(risk.id+' · '+priority+' · '+title,example,'[ ] '+action,'NIST SP 800-53 Rev. 5: '+matrix[risk.id][0],
   ...risk.implementation_steps.map(s=>'[ ] '+s.owner+' — '+s.action),
   ...risk.validation_scenarios.map(v=>v.id+' · '+v.setup+' → '+v.expected),'Evidence: __________  Owner: __________','');
 }
 report=lines.join('\n');step(2);
};
by('save').onclick=()=>{
 const link=document.createElement('a');
 link.href=URL.createObjectURL(new Blob([report],{type:'text/plain;charset=utf-8'}));
 link.download='security-assessment.txt';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),5000);
};
