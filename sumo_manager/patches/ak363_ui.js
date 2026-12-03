/* v360 二人相撲:親と子の進め方のうち短いほうに合わせる(ダルマさん「親が 千秋楽まで進める 初日まで進める を選択すると子も強制的に進む?」→案→「実施」)。
   1 週間を過ごす < 初日まで進める、次の日を取る < 千秋楽まで進める。子が準備しないまま待つ時間がたったとき(待たずに進めるも)は、短いほう(1 週・1 日)にする。
   変えたときは部屋日誌(ニュース)に「短いほうに合わせて ○○ で進めました」。 */
const MP_SHORT={doToBasho:'doWeekUI',stepAll:'stepDay'};
function mpPickAct(h,g){const s=MP_SHORT[h];if(!s)return h;
 const k=(g&&(g===s||g===h))?(g===s?s:h):s;
 if(k!==h){try{addNews('〔二人相撲〕'+(g?'子は「'+(MP_ACT[g]||g)+'」を選んだので、':'子の準備がなかったので、')+'短いほうに合わせて「'+MP_ACT[k]+'」で進めました(親は「'+MP_ACT[h]+'」)。');}catch(e){}try{toast('短いほうに合わせて「'+MP_ACT[k]+'」で進めました');}catch(e){}}
 return k;}
