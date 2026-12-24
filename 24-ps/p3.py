def first_lettre(words):
        
    first=words[0]
    
    for i in range(0,len(words)):
        if words[i] < first:
            first = words[i]
            
    print( first)

first_lettre(["grap","mango","apple","bananna"])
