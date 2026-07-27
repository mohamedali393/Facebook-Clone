const profileToggleIcon = document.getElementById('profile');
const toggleMenu = document.getElementById('toggle-menu');
const switchDarkModeBtn = document.querySelector('.btn-darkmode');
const closeBtns = document.querySelectorAll('.btn-close');
const alerts = document.querySelectorAll('.alert');

if(profileToggleIcon){
    profileToggleIcon.addEventListener('click',() => {
        toggleMenu.classList.toggle('toggle-menu-max-height');
    })
}

if(switchDarkModeBtn){
    switchDarkModeBtn.addEventListener('click',() => {
        switchDarkModeBtn.classList.toggle('btn-darkmode-on');
        let theme = localStorage.getItem('theme') || 'light-mode';
        if(theme === 'light-mode'){
            theme = 'dark-mode';
        } else {
            theme = 'light-mode';
        }
        localStorage.setItem('theme',theme);
        
        document.querySelector('html').classList.toggle('dark-mode');
    });
}

const theme = localStorage.getItem('theme');
if(theme === 'light-mode'){
    document.querySelector('html').classList.remove('dark-mode');
    switchDarkModeBtn.classList.remove('btn-darkmode-on');
} else {
    document.querySelector('html').classList.add('dark-mode');
    switchDarkModeBtn.classList.add('btn-darkmode-on');
}

if(closeBtns){
    closeBtns.forEach(btn => {
        btn.addEventListener('click',function(e){
            const alert = e.target.closest('.alert');
            alert.parentElement.removeChild(alert);
            console.log(alert);
            
        })
    })
}

if(alerts){
    alerts.forEach(alert => {
        setTimeout(function(){
            alert.parentElement.removeChild(alert);
        },3000);
    })
}