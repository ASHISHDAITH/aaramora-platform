(()=>{"use strict";
const startButton=document.getElementById("sound-start");
const pauseButton=document.getElementById("sound-pause");
const stopButton=document.getElementById("sound-stop");
const volumeSlider=document.getElementById("sound-volume");
const volumeValue=document.getElementById("sound-volume-value");
const soundStatus=document.getElementById("sound-status");
if(startButton&&pauseButton&&stopButton&&volumeSlider&&soundStatus){
 let context=null,master=null,scheduler=null,nextLoopAt=0;
 const loopLength=16;
 const chords=[
  [130.81,164.81,196.00,246.94],
  [110.00,130.81,164.81,196.00],
  [87.31,110.00,130.81,164.81],
  [98.00,123.47,146.83,196.00]
 ];
 const melody=[392.00,493.88,587.33,523.25,440.00,392.00,349.23,392.00];
 const getAudioConstructor=()=>window.AudioContext||window.webkitAudioContext;
 function setVolume(){
  const value=Number(volumeSlider.value)/40;
  volumeValue.textContent=value===0?"Muted":value<.18?"Very low":value<.55?"Low":"Moderate";
  if(master&&context)master.gain.setTargetAtTime(value*.38,context.currentTime,.12);
 }
 function makePad(frequency,when,duration){
  const oscillator=context.createOscillator();
  const envelope=context.createGain();
  const filter=context.createBiquadFilter();
  oscillator.type="sine";
  oscillator.frequency.setValueAtTime(frequency,when);
  filter.type="lowpass";
  filter.frequency.setValueAtTime(900,when);
  filter.Q.setValueAtTime(.35,when);
  envelope.gain.setValueAtTime(.0001,when);
  envelope.gain.linearRampToValueAtTime(.12,when+1.15);
  envelope.gain.setValueAtTime(.105,when+duration-1.05);
  envelope.gain.exponentialRampToValueAtTime(.0001,when+duration);
  oscillator.connect(filter);
  filter.connect(envelope);
  envelope.connect(master);
  oscillator.start(when);
  oscillator.stop(when+duration+.04);
 }
 function makeBell(frequency,when){
  const oscillator=context.createOscillator();
  const envelope=context.createGain();
  oscillator.type="sine";
  oscillator.frequency.setValueAtTime(frequency,when);
  envelope.gain.setValueAtTime(.0001,when);
  envelope.gain.linearRampToValueAtTime(.045,when+.09);
  envelope.gain.exponentialRampToValueAtTime(.0001,when+1.55);
  oscillator.connect(envelope);
  envelope.connect(master);
  oscillator.start(when);
  oscillator.stop(when+1.6);
 }
 function scheduleLoop(when){
  chords.forEach((chord,index)=>{
   const chordStart=when+index*4;
   chord.forEach(frequency=>makePad(frequency,chordStart,3.8));
  });
  melody.forEach((frequency,index)=>makeBell(frequency,when+.75+index*1.9));
 }
 function scheduleAhead(){
  if(!context||context.state!=="running")return;
  while(nextLoopAt<context.currentTime+5){
   scheduleLoop(nextLoopAt);
   nextLoopAt+=loopLength;
  }
 }
 function beginScheduler(){
  if(nextLoopAt<context.currentTime+.15)nextLoopAt=context.currentTime+.2;
  scheduleAhead();
  if(scheduler)clearInterval(scheduler);
  scheduler=setInterval(scheduleAhead,1000);
 }
 async function startSound(){
  const AudioConstructor=getAudioConstructor();
  if(!AudioConstructor){
   soundStatus.textContent="This browser does not support local audio synthesis. You can still use the puzzle and reflection.";
   return;
  }
  try{
   if(!context){
    context=new AudioConstructor();
    master=context.createGain();
    master.gain.value=0;
    master.connect(context.destination);
    setVolume();
    nextLoopAt=context.currentTime+.2;
   }
   await context.resume();
   beginScheduler();
   startButton.textContent="Sound is playing";
   startButton.disabled=true;
   pauseButton.disabled=false;
   stopButton.disabled=false;
   soundStatus.textContent="Soundscape playing. Use Pause or Stop whenever you like.";
  }catch(error){
   soundStatus.textContent="Audio could not start in this browser. The other activities remain available.";
  }
 }
 async function pauseSound(){
  if(!context||context.state!=="running")return;
  if(scheduler){clearInterval(scheduler);scheduler=null;}
  await context.suspend();
  startButton.textContent="Resume soundscape";
  startButton.disabled=false;
  pauseButton.disabled=true;
  soundStatus.textContent="Sound paused. Resume or stop whenever you choose.";
 }
 async function stopSound(){
  if(scheduler){clearInterval(scheduler);scheduler=null;}
  if(context){
   const oldContext=context;
   context=null;master=null;nextLoopAt=0;
   try{await oldContext.close();}catch(error){}
  }
  startButton.textContent="Start soundscape";
  startButton.disabled=false;
  pauseButton.disabled=true;
  stopButton.disabled=true;
  soundStatus.textContent="Sound stopped. Nothing is playing.";
 }
 startButton.addEventListener("click",startSound);
 pauseButton.addEventListener("click",pauseSound);
 stopButton.addEventListener("click",stopSound);
 volumeSlider.addEventListener("input",setVolume);
 setVolume();
}

const puzzleGrid=document.getElementById("puzzle-grid");
if(puzzleGrid){
 const status=document.getElementById("puzzle-status");
 const hint=document.getElementById("puzzle-hint-text");
 const hintButton=document.getElementById("puzzle-hint");
 const revealButton=document.getElementById("puzzle-reveal");
 const newPuzzleButton=document.getElementById("puzzle-new");
 const resetButton=document.getElementById("puzzle-reset");
 const targetWord=document.getElementById("puzzle-target-word");
 const puzzleBank=[
  {word:"PAUSE",hint:"A quiet word for taking a moment before the next thing."},
  {word:"SPACE",hint:"Look for a word that can mean room to pause."},
  {word:"BEGIN",hint:"A word for starting, even with one small step."},
  {word:"RESET",hint:"A word for starting an activity again."},
  {word:"ALLOW",hint:"A reminder that you can make room for what you feel."},
  {word:"SMALL",hint:"Think of a gentle-sized next step."},
  {word:"STILL",hint:"A word that can mean quiet or not moving."},
  {word:"LIGHT",hint:"Look for a word associated with brightness."},
  {word:"FOCUS",hint:"A word for bringing attention to one thing."},
  {word:"TRUST",hint:"A word for confidence or reliance. It is fine to skip this one."}
 ];
 let currentPuzzleIndex=-1;
 let currentPuzzle=null;
 let currentPath=[];
 let tiles=[];
 const selected=[];
 let answerRevealed=false;
 function shuffled(values){
  const result=values.slice();
  for(let index=result.length-1;index>0;index--){
   const swap=Math.floor(Math.random()*(index+1));
   [result[index],result[swap]]=[result[swap],result[index]];
  }
  return result;
 }
 function makePath(){
  const starts=shuffled(Array.from({length:25},(_,index)=>index));
  for(const first of starts){
   const path=[first];
   const used=new Set(path);
   function extend(last){
    if(path.length===5)return true;
    const row=Math.floor(last/5);
    const col=last%5;
    const neighbours=[];
    for(let rowStep=-1;rowStep<=1;rowStep++){
     for(let colStep=-1;colStep<=1;colStep++){
      if(rowStep===0&&colStep===0)continue;
      const nextRow=row+rowStep;
      const nextCol=col+colStep;
      if(nextRow<0||nextRow>4||nextCol<0||nextCol>4)continue;
      const candidate=nextRow*5+nextCol;
      if(!used.has(candidate))neighbours.push(candidate);
     }
    }
    for(const candidate of shuffled(neighbours)){
     used.add(candidate);
     path.push(candidate);
     if(extend(candidate))return true;
     path.pop();
     used.delete(candidate);
    }
    return false;
   }
   if(extend(first))return path.slice();
  }
  return [0,6,12,18,24];
 }
 function clearSelection(){
  selected.splice(0,selected.length);
  answerRevealed=false;
  tiles.forEach(tile=>{
   tile.setAttribute("aria-pressed","false");
   tile.classList.remove("is-answer");
  });
 }
 function selectTile(tile){
  if(answerRevealed)clearSelection();
  if(selected.length===5)clearSelection();
  const row=Number(tile.dataset.row);
  const col=Number(tile.dataset.col);
  const previous=selected[selected.length-1];
  if(previous===tile){
   selected.pop();
   tile.setAttribute("aria-pressed","false");
   status.textContent="Last letter removed. Continue when ready.";
   return;
  }
  if(selected.includes(tile))return;
  if(previous){
   const rowGap=Math.abs(row-Number(previous.dataset.row));
   const colGap=Math.abs(col-Number(previous.dataset.col));
   if(rowGap>1||colGap>1||(rowGap===0&&colGap===0)){
    clearSelection();
    status.textContent="Choose a neighbouring letter to make a connected path. Your selection has been reset.";
    return;
   }
  }
  selected.push(tile);
  tile.setAttribute("aria-pressed","true");
  const word=selected.map(item=>item.textContent.trim()).join("");
  if(selected.length===5){
   if(word===currentPuzzle.word){
    status.textContent="You found "+currentPuzzle.word+". Nothing else is needed; choose New puzzle whenever you like.";
   }else{
    status.textContent="That path does not spell "+currentPuzzle.word+". There is no penalty. Try again or reveal the path.";
    clearSelection();
   }
  }else{
   status.textContent=selected.length+" of 5 letters selected.";
  }
 }
 function renderPuzzle(){
  const letters=Array.from({length:25},()=>
   String.fromCharCode(65+Math.floor(Math.random()*26))
  );
  currentPath=makePath();
  currentPath.forEach((cell,index)=>{letters[cell]=currentPuzzle.word[index];});
  puzzleGrid.replaceChildren();
  tiles=[];
  letters.forEach((letter,index)=>{
   const row=Math.floor(index/5);
   const col=index%5;
   const tile=document.createElement("button");
   tile.type="button";
   tile.className="qs-letter";
   tile.dataset.row=String(row);
   tile.dataset.col=String(col);
   tile.setAttribute("aria-label","Row "+(row+1)+", column "+(col+1)+", letter "+letter);
   tile.setAttribute("aria-pressed","false");
   tile.textContent=letter;
   tile.addEventListener("click",()=>selectTile(tile));
   tiles.push(tile);
   puzzleGrid.append(tile);
  });
  puzzleGrid.setAttribute("aria-label","Five by five letter puzzle. Find "+currentPuzzle.word+".");
  targetWord.textContent=currentPuzzle.word;
  hint.textContent=currentPuzzle.hint;
  hint.hidden=true;
  hintButton.textContent="Show a hint";
  hintButton.setAttribute("aria-expanded","false");
  status.textContent="New puzzle ready. Find "+currentPuzzle.word+". You can choose another at any time.";
 }
 function startNewPuzzle(){
  const choices=puzzleBank.map((puzzle,index)=>index)
   .filter(index=>index!==currentPuzzleIndex);
  currentPuzzleIndex=choices[Math.floor(Math.random()*choices.length)];
  currentPuzzle=puzzleBank[currentPuzzleIndex];
  clearSelection();
  renderPuzzle();
 }
 function showAnswer(){
  clearSelection();
  currentPath.forEach(cell=>{
   const tile=tiles[cell];
   if(tile){
    tile.classList.add("is-answer");
    tile.setAttribute("aria-pressed","true");
   }
  });
  answerRevealed=true;
  status.textContent="One possible path for "+currentPuzzle.word+" is highlighted. You can reset or choose New puzzle."
 }
 hintButton.addEventListener("click",()=>{
  hint.hidden=!hint.hidden;
  hintButton.textContent=hint.hidden?"Show a hint":"Hide hint";
  hintButton.setAttribute("aria-expanded",String(!hint.hidden));
 });
 revealButton.addEventListener("click",showAnswer);
 newPuzzleButton.addEventListener("click",startNewPuzzle);
 resetButton.addEventListener("click",()=>{
  clearSelection();
  hint.hidden=true;
  hintButton.textContent="Show a hint";
  hintButton.setAttribute("aria-expanded","false");
  status.textContent="Puzzle reset. Find "+currentPuzzle.word+" whenever you are ready.";
 });
 startNewPuzzle();
}

const stepsWrapper=document.getElementById("reflection-steps");
if(stepsWrapper){
 const steps=Array.from(stepsWrapper.querySelectorAll("[data-reflection-step]"));
 const navigation=document.getElementById("reflection-navigation");
 const back=document.getElementById("reflection-back");
 const next=document.getElementById("reflection-next");
 const review=document.getElementById("reflection-review");
 const summary=document.getElementById("reflection-summary");
 const status=document.getElementById("reflection-status");
 const choice=document.getElementById("reflection-next-step");
 const choiceStatus=document.getElementById("reflection-choice");
 const progressLabel=document.getElementById("reflection-progress-label");
 const progressFill=document.getElementById("reflection-progress-fill");
 let current=0;
 function showStep(index){
  current=Math.max(0,Math.min(steps.length-1,index));
  steps.forEach((step,i)=>step.hidden=i!==current);
  back.disabled=current===0;
  next.textContent=current===steps.length-1?"Review my notes":"Next";
  if(progressLabel)progressLabel.textContent="Step "+(current+1)+" of "+steps.length;
  if(progressFill)progressFill.style.width=((current+1)/steps.length*100)+"%";
  status.textContent="Step "+(current+1)+" of "+steps.length+". You can skip any question.";
 }
 function showReview(){
  summary.replaceChildren();
  steps.forEach((step,index)=>{
   const heading=step.querySelector("h3")?.textContent||"Reflection note";
   const textarea=step.querySelector("textarea");
   const item=document.createElement("article");
   item.className="qs-summary-item";
   const title=document.createElement("h4");
   title.textContent=heading;
   const note=document.createElement("p");
   note.textContent=textarea?.value.trim()||"No note added.";
   const editButton=document.createElement("button");
   editButton.type="button";
   editButton.className="quiet-button qs-summary-edit";
   editButton.textContent="Edit this answer";
   editButton.setAttribute("aria-label","Edit answer: "+heading);
   editButton.addEventListener("click",()=>{
    review.hidden=true;
    stepsWrapper.hidden=false;
    navigation.hidden=false;
    showStep(index);
    textarea?.focus();
   });
   item.append(title,note,editButton);
   summary.append(item);
  });
  stepsWrapper.hidden=true;
  navigation.hidden=true;
  review.hidden=false;
  status.textContent="Your notes are shown only on this page. Nothing has been saved or sent.";
 }
 function resetReflection(){
  steps.forEach(step=>{
   const textarea=step.querySelector("textarea");
   if(textarea)textarea.value="";
  });
  choice.value="";
  choiceStatus.textContent="You do not have to choose a next step now.";
  summary.replaceChildren();
  review.hidden=true;
  stepsWrapper.hidden=false;
  navigation.hidden=false;
  showStep(0);
  status.textContent="Your notes have been cleared from this page.";
 }
 back.addEventListener("click",()=>showStep(current-1));
 next.addEventListener("click",()=>{
  if(current<steps.length-1)showStep(current+1);
  else showReview();
 });
 document.getElementById("reflection-clear")?.addEventListener("click",resetReflection);
 document.getElementById("reflection-clear-review")?.addEventListener("click",resetReflection);
 document.getElementById("reflection-edit")?.addEventListener("click",()=>{
  review.hidden=true;
  stepsWrapper.hidden=false;
  navigation.hidden=false;
  showStep(steps.length-1);
  steps[steps.length-1].querySelector("textarea")?.focus();
 });
 choice.addEventListener("change",()=>{
  choiceStatus.textContent=choice.value?"You selected: "+choice.value+". This is your choice, not a recommendation generated by the page.":"You do not have to choose a next step now.";
 });
 showStep(0);
}
})();
