function getComputerChoice() {
    randomNumber = Math.random()
    if (randomNumber <= 0.33) {
        return "rock";
    } else if (0.66 >= randomNumber > 0.33) {
        return "paper";
    } else {
        return "scissors";
    }
}

function getHumanChoice() {
    
}

console.log(getComputerChoice())