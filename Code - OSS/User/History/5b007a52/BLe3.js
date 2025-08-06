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

function playGame() {
    function playRound(player, computer) {
        const outcomes = {
            "rock": { "rock": "It's a tie!", "paper": "You lose!", "scissors": "You win!" },
            "paper": { "rock": "You win!", "paper": "It's a tie!", "scissors": "You lose!" },
            "scissors": { "rock": "You lose!", "paper": "You win!", "scissors": "It's a tie!" },
        };
    
        let gaming = outcomes[player][computer];
    
        if (gaming == "You win!") {
            humanScore++;
        } else if (gaming == "You lose!") {
            computerScore++;
        }
     
        return gaming;
    }
    for (let i = 0; i < 5; i++) {
        playRound(getHumanChoice(), getComputerChoice());
    }
    return humanScore, computerScore;
}

let human, comp = playGame()
console.log(human, comp)
