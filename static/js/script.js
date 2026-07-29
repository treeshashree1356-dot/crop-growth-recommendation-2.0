document.addEventListener("DOMContentLoaded", function () {

    console.log("Crop Recommendation System Loaded");

    const inputs = document.querySelectorAll("input");

    inputs.forEach(function(input){

        input.addEventListener("focus", function(){

            this.style.background = "#f1f8e9";

        });

        input.addEventListener("blur", function(){

            this.style.background = "white";

        });

    });

});