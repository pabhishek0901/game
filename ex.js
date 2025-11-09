
function validateUpperCase(text) {
    let c=false;
    for(let i=0;i<text.length;i++){
        if(text[i]>'A' && text[i]<'Z'){
            c=true;
            break;
        }
    }
  if (c) {
    console.log("The text contains uppercase characters!");
  } 
  else {
    console.log("No uppercase characters found.");
  }

}
validateUpperCase("ello");
