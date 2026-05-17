const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

// 1) pozdrav uživatele
function pozdravUzivatele() {
    rl.question("Jak se jmenuješ? ", (jmeno) => {
        console.log("Ahoj " + jmeno);

        // po pozdravu pokračujeme na samohlásky
        pocetSamohlasekZeVstupu();
    });
}

// 2) počítání samohlásek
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

// 3) vezme vstup od uživatele a spočítá samohlásky
function pocetSamohlasekZeVstupu() {
    rl.question("Zadej slovo: ", (slovo) => {
        let vysledek = pocetSamohlasek(slovo);

        console.log("Počet samohlásek:", vysledek);

        rl.close();
    });
}

// spuštění programu
pozdravUzivatele();
