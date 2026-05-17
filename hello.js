function pozdravUzivatele() {
    let jmeno = prompt("Jak se jmenuješ?");
    console.log("Ahoj " + jmeno);
}

pozdravUzivatele();


// funkce pro počítání samohlásek ve slově
function pocetSamohlasek(slovo) {
    let samohlasky = "aeiouáéěíóúyAEIOUYÁÉĚÍÓÚÝ";
    let pocet = 0;

    for (let i = 0; i < slovo.length; i++) {
        if (samohlasky.includes(slovo[i])) {
            pocet++;
        }
    }

    return pocet;
}

// příklad použití
console.log("Počet samohlásek:", pocetSamohlasek("ahoj svete"));
