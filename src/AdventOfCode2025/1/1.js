import * as fs from 'node:fs';

const START = 50;

const input = fs.readFileSync('input.txt', 'utf8');

const commands = input.split('\n'); // get array of strings

let current = START;
let result = 0;

commands.map(command => {

  const value = Number(command.slice(1));

  for (let i = 0; i < value; i++) {
    if (command.startsWith('L')) {
      current = (current - 1 + 100) % 100;
    }

    if (command.startsWith('R')) {
      current = (current + 1) % 100;
    }

    if (current === 0) result++;
  }

});

console.log(result);

