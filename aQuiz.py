# -*- coding: utf-8 -*-
"""
Created on Mon Aug 18 12:02:09 2025

@author: USER
"""

flashcards = {
    #Question 1
    "What does QPM stand for?": [
        "Quarterly projection model"],
        
    #Question 2
    "The policy trilemna (monetary economics) states that its impossible to have:" : [
        
        {
        "fixed exchange rate", "full capital mobility", 
        "monetary policy independence", "independent monetary policy"}
    
        ],
    
    
    #Question 3
    "If you choose to give up a fixed exchange rate, you will have: ": [
        
        {"independent monetary policy",  "full capital mobility", 
         "monetary policy independence"}
        
        ],
    
    
    #Question 4
    "If you have a floating exchange rate, the other two options are: ": [
        
        {"independent monetary policy", "full capital mobility", 
         "monetary policy independence"}
        
        ],
    
    
    #Question 5
    "If you choose to give up full capital mobility, you will have: ": [
        
        {"independent monetary policy", "fixed exchange rate", 
         "monetary policy independence"}
        
        ],
    
    
    #Question 6
    "If you have limited capital mobility, the other two options are: ": [
        
        {"independent monetary policy", "fixed exchange rate", 
         "monetary policy independence"}
        ],
    
    
    #Question 7
    "If you choose to give up independent monetary policy, you will have: ": [
        
        {"fixed exchange rate", "full capital mobility"}
        
        ],
    
    
    #Question 8
    "If you country inherits its monetary policy, it controls: ": [
        
        {"fixed exchange rate", "full capital mobility"}
                
        ],
    
    
    #Question 9
    "What are the five transmission channels for monetary policy: ": [
        {"asset price channel", "credit channel", 
         "interest rate channel", "exchange rate channel" , "expectations"}
        ]
    
    }
    
    
import random 

quest = list(flashcards.keys())
random.shuffle(quest)


for q in quest:
    tellme = input(f"\n{q} \n Type in your answer").strip().lower()
    
    theAns = flashcards[q]
    correct = False
    
    for ans in theAns:
        if all(words in tellme for words in ans):
            correct = True
            break
        
        
    if correct:
        print("yay!")
        
    else:
        print("no, sorry: ")
        for words in theAns[0]:
            print(f"\n{words}")