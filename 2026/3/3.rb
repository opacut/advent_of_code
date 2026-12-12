require 'pp'

test = false
FILE = test ? "example_30.txt" : "input.txt"

file = File.open(FILE).readlines.map(&:chomp).map(&:chars)
height = file.length
width = file[0].length
pp "size #{height}, #{width}"

squares = 0

height.times do |h_index|
  width.times do |w_index|
    if file[h_index][w_index] == '.'
      next
    end
    top_left = file[h_index][w_index]
    for w_index_2 in w_index+1...width do 
      if file[h_index][w_index_2] == '.'
        next
      end
      top_right = file[h_index][w_index]
      square_size = w_index_2 - w_index
      if file[h_index+square_size]
        if file[h_index+square_size][w_index]
          if file[h_index+square_size][w_index] == '#'        
            if file[h_index+square_size][w_index_2]
              if file[h_index+square_size][w_index_2] == '#'
                squares += 1
              end
            end
          end
        end
      end
    end
  end
end

pp "#{squares} squares"
