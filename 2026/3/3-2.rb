require 'pp'
require 'set'

test = false
FILE = test ? "example_2-195.txt" : "input.txt"

file = File.open(FILE).readlines.map(&:chomp).map(&:chars)
height = file.length
width = file[0].length
pp "size #{height}, #{width}"

squares = 0

trees = Set.new
height.times do |h_index|
  width.times do |w_index|
    if file[h_index][w_index] == '#'
      trees << [h_index, w_index]
    end
  end
end

trees.each do |tree|
  trees_to_right = trees.select { |h_index, w_index| h_index >= tree[0] && w_index > tree[1] }
  trees_to_right.each do |tree_to_right|
    vector = [tree_to_right[0] - tree[0], tree_to_right[1] - tree[1]]
    if trees.include?([tree[0]+vector[1], tree[1]-vector[0]])
      if trees.include?([tree_to_right[0]+vector[1], tree_to_right[1]-vector[0]])
        squares += 1
      end
    end 
  end
end

print "\nThere are #{squares} squares.\n"