/* Тема: применяется до отрисовки страницы, чтобы не было мигания. Сохранённый выбор > системная настройка */
(function(){try{var t=localStorage.getItem('ps_theme');if(t!=='dark'&&t!=='light'){t=(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light';}document.documentElement.setAttribute('data-theme',t);}catch(e){}})();
