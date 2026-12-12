require 'pp'

test = false
FILE = test ? "example.txt" : "input.txt"

file = File.open(FILE).readlines.map(&:chomp)

items = Hash.new

file.each do |line|
  items[line] = 0
end

file.each do |line|
  items[line] += 1
end
a,b,c,*d = items.sort_by {|_key, value| value}

res = Integer(a[0])*Integer(b[0])*Integer(c[0]) 
pp res