<script>/* v327 タブは画面ごとの切り替えだけにする(ダルマさん「タブ 画面ごとの切り替えだけにする」)。
 「部屋の上の窓で開く」(v? の popOn・localStorage smPop)をやめ、いつも smPop='0'。設定の「タブの開き方」の欄も出さない。 */
(function(){try{localStorage.setItem('smPop','0');}catch(e){}
 if(typeof popSet==='function')window.popSet=function(){try{localStorage.setItem('smPop','0');}catch(e){}render();};
 const sh=sysHTML;sysHTML=function(){return sh().replace(/<div class="pn"><h2>タブの開き方<\/h2>[\s\S]*?<\/p><\/div>/,'');};
 try{render();}catch(e){}
})();
</script>
