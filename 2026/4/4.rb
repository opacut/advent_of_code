test = false
FILE = test ? "example.txt" : "input.txt"

file = File.open(FILE).readlines.map(&:chomp)
