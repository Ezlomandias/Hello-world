const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});


function pozdravUzivatele() {
    rl.question("Jak se jmenuješ? ", (jmeno) => {
        console.log("Ahoj " + jmeno);

  
        pocetSamohlasekZeVstupu();
    });
}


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


function pocetSamohlasekZeVstupu() {
    rl.question("Zadej slovo: ", (slovo) => {
        let vysledek = pocetSamohlasek(slovo);

        console.log("Počet samohlásek:", vysledek);

        rl.close();
    });
}


pozdravUzivatele();
