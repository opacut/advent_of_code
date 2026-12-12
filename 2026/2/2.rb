require 'pp'

test = false
FILE = test ? "example.txt" : "input.txt"

waypoints = "roygbv".chars

programs = File.open(FILE).readlines.map(&:chomp).map(&:chars)

programs.each do |program|
  items = Hash.new
  waypoints.each do |instruction|
    items[instruction] = 0
  end

  program.each do |instruction|
    items[instruction] += 1
  end


  optimized_program = [
    Array.new(items['r']) {'r'}, 
    Array.new(items['v']) {'v'}, 
    Array.new(items['b']) {'b'}, 
    Array.new(items['g']) {'g'}, 
    Array.new(items['y']) {'y'}, 
    Array.new(items['o']) {'o'}]
  .flatten
  
  program = optimized_program
  
  tape_position = 1
  steps = 0
  program.each do |next_step|
    waypoints.length.times do |n|
      if waypoints[tape_position] == next_step
        steps += 1
        tape_position += 1
        if tape_position == 6
          tape_position = 0
        end
        break
      end
      steps += 1
      tape_position += 1
      if tape_position == 6
        tape_position = 0
      end
    end
  end
  print "steps needed for program: #{steps}\n"
  steps = 0
  tape_position = 0
end
