function getComputerChoice() {
    let randomNumber = Math.random()
    if (randomNumber <= 0.33) {
        return "rock";
    } else if (0.66 >= randomNumber > 0.33) {
        return "paper";
    } else {
        return "scissors";
    }
}

function getHumanChoice() {
    let userInput = prompt("Rock, paper, or scissors? ")
    if (userInput == "rock") {
        return "rock";
    } else if (userInput == "paper") {
        return "paper";
    } else if (userInput == "scissors") {
        return "scissors";
    } else {
        return getComputerChoice();
    }
}

humanScore = 0;
computerScore = 0;

function playRound(humanChoice, computerChoice) {

}