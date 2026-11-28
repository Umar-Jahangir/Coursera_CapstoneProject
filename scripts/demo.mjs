const base=process.env.ACCOUNTOPS_URL??'http://127.0.0.1:8080';
const customers=[
  ['Maya Rao','Meridian Works','active'],['Oliver Shah','Northstar Research','active'],
  ['Zoya Iyer','Orchid Supply','pending'],['Liam Sen','Summit Analytics','active'],
  ['Ishaan Patel','Arcwater Systems','inactive'],['Nila Verma','Fieldstone Services','active'],
  ['Avery Chen','Harbor Labs','pending'],['Jordan Malik','Pinewell Studio','active'],
];
for (const [name,company,status] of customers) {
  const email=name.toLowerCase().replaceAll(' ','.')+'@example.test';
  const response=await fetch(base+'/api/accounts',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name,email,company,status})});
  if(![201,409].includes(response.status)) throw Error(await response.text());
  console.log(response.status,name);
}
