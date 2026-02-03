# =========================
# Avneet Kaur     200563266
# Anthony Damaso  200636049
# Dhruvita Bhatt  200612383
# Quinn Faulkner  200509061
# =========================
# 2026-02-03
# 1:40
"""
# This program emulates the packet sending and recieving 
process that is utilized by the TCPIP protocol to send data across the internet
"""
# Import statements
import random
import time

# Get user input
totalDataSet = input("Please input the sentence to be sent")

# Define total packets global variable
totalPackets = []

# Function one
def makePackets(input):
  
  global totalPackets # Use global variable
  
  # Split the data into a list
  totalDataSetList = totalDataSet.split()
  
  # For each word in the data set..
  for i in range(len(totalDataSetList)):

    # Append a packet into the global packets
    totalPackets.append([i, totalDataSetList[i]])
  
  # Shuffle the total packets so they are in random order
  random.shuffle(totalPackets)
  

# Function two
def getPacketByIndex(index):
  global totalPackets # Use global variable
  
  # Get packet by index (minus 1)
  packet = totalPackets[index-1]
  
  # Print the packet's contents
  print(packet)
  
  # Wait for one second
  time.sleep(1)
  
  # Return it
  return packet

# Function three
# Quinn's Function
def packetReceiver(inputList):
  
  global totalPackets # Use global variable
  
  # Define the recieved packet's list
  recievedPackets = []
  
  # For each packet in the global variable
  for i in range(1, len(inputList)):
    
    # Call Function two with an int argument
    recievedPackets.append(getPacketByIndex(i))

  # If a packet is missing call function three
  if len(recievedPackets) != len(totalPackets):
    
    # For each total packet
    for i in range(len(totalPackets)):
      
      # If the total packet's length is not the same as the recieved packets
      if totalPackets[i] not in recievedPackets:
        # Get the missing packet list
        missingPacket = getMissingPacket(i)

        # Let the user know which was missing
        print(str(missingPacket[0]) + " was missing")
        
        # Append it to the list
        recievedPackets.append(missingPacket[0])

  # Sort the packets
  recievedPackets.sort()
  
  # Return the recieved & sorted packets
  return recievedPackets
  
#Function 4
def getMissingPacket(index):
  global totalPackets # Use global variable
  
  # Return the missing packet as a list
  return [totalPackets[index]]

# Create the packets from the data set
makePackets(totalDataSet)

# Recieve them
outputData = packetReceiver(totalPackets)

# Print the output data
print("Received Data")
print(outputData)

