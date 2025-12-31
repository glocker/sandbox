import * as fs from 'node:fs';

const START = 50;

const input = fs.readFileSync('input.txt', 'utf8');

const commands = input.split('\n'); // get array of strings

let current = START;
let result = 0;

commands.map(command => {

  const value = Number(command.slice(1));

  if (command.startsWith('L')) {
    current = (current - value) % 100;
  }

  if (command.startsWith('R')) {
    current = (current + value) % 100;
  }

  if (current < 0) {
    current += 100;
  }

  if (current === 0) {
    result++;
  }

});

console.log(result);

