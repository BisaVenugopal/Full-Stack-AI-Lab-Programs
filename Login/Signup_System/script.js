(function(){
const form = document.getElementById('regForm');
const get = id => document.getElementById(id);


function setErr(id,msg)
{
     const el = get(id); 
     if(el) el.textContent = msg || ''; 
}
function validEmail(email)
{ return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

 }
function validPhone(p){ 
    return /^\+?\d[\d\s-]{6,}$/.test(p);
 }
function ageFromDOB(dobStr){ 
    if(!dobStr) return null;
     const dob = new Date(dobStr); 
     const diff = Date.now() - dob.getTime(); 
     return Math.floor(diff / (1000*60*60*24*365.25));
     }


form.addEventListener('submit', e=>{
e.preventDefault();
// clear
['err-fullName','err-email','err-password','err-confirm','err-phone','err-dob','err-terms'].forEach(id=>setErr(id,''));
get('result').textContent='';


const data = {
fullName: get('fullName').value.trim(),
email: get('email').value.trim(),
password: get('password').value,
confirm: get('confirm').value,
phone: get('phone').value.trim(),
dob: get('dob').value,
country: get('country').value,
terms: get('terms').checked
};


let valid = true;
if(data.fullName.length < 3)
    { 
        setErr('err-fullName','Please enter your full name (min 3 characters)'); 
        valid=false; }
if(!data.email || !validEmail(data.email))
    { setErr('err-email','Please enter a valid email'); 
        valid=false; }
if(!data.password || data.password.length < 8)
    { setErr('err-password','Password must be at least 8 characters'); 
        valid=false; }
if(data.password !== data.confirm)
    { setErr('err-confirm','Passwords do not match'); 
        valid=false; }
if(data.phone && !validPhone(data.phone))
    { setErr('err-phone','Please enter a valid phone number');
         valid=false; }
const age = ageFromDOB(data.dob);
if(age !== null && age < 13){ setErr('err-dob','You must be at least 13 years old'); valid=false; }
if(!data.terms)
    { setErr('err-terms','You must accept the terms to continue'); valid=false; }


if(!valid){ get('result').innerHTML = '<div class="error">Please fix the errors above and try again.</div>'; return; }


// simulate success
try{ localStorage.setItem('registeredUser', JSON.stringify({name: data.fullName, email: data.email})); }catch(e){}
get('result').innerHTML = '<div class="success">Account created successfully! Welcome, ' + (data.fullName.split(' ')[0] || '') + '.</div>';
form.reset();
});


get('btnReset').addEventListener('click', ()=>{
form.reset();
['err-fullName','err-email','err-password','err-confirm','err-phone','err-dob','err-terms'].forEach(id=>setErr(id,''));
get('result').textContent='';
});


// prefill
try{
const saved = JSON.parse(localStorage.getItem('registeredUser'));
if(saved){ get('email').value = saved.email || ''; get('fullName').value = saved.name || '' }
}catch(e){}
})();