# this file has helper functions 
# each function connects to the database and runs sql commands

import sqlite3

def get_all_riddles():
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object

    # get all Questions from database
    all_riddles = conn.execute(
        """
        SELECT *
        FROM riddles
        """).fetchall()  
    
    conn.close()

    return all_riddles

def increment_riddle_column(column, id):
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object

    conn.execute(
        f"""UPDATE riddles 
        SET {column} = {column} + 1 
        WHERE id = ?""",(id,)
    )

    conn.commit()
    conn.close()

# returns num_riddles of random riddles
def get_random_riddles(num):
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object
    
    random_riddles = conn.execute(
            f"""
            SELECT *
            from riddles
            ORDER BY random()
            limit {num}"""
        ).fetchall() 
    
    conn.close()
    
    return random_riddles

def update_difficulty(riddle):
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object

    if riddle['correct_guesses']/riddle['total_guesses'] < 0.3:
        difficulty = 'hard'
    elif riddle['correct_guesses']/riddle['total_guesses'] < 0.6:
        difficulty = 'medium'
    else:
        difficulty = 'easy'
    conn.execute(
        f"""UPDATE riddles 
        SET difficulty = ?
        WHERE id = ?""",(difficulty, riddle['id'],)
    )

    conn.commit()
    conn.close()

def get_riddles_difficulty(difficulty, num_riddles):
    conn = sqlite3.connect('database.db') # connect to database
    conn.row_factory = sqlite3.Row  #converts row to dictionary object
    
    leveled_riddles = conn.execute(
            f"""
            SELECT *
            from riddles
            WHERE difficulty = ?
            ORDER BY random()
            limit ?""", (difficulty, num_riddles)
        ).fetchall() 
    
    conn.close()
    
    return leveled_riddles


if __name__=="__main__":
    # -- run python helpers.py to test your helper functions
    # use comments to test section by section 

    # gets all Riddles from db and prints each ID and question
    # all_riddles = get_all_riddles()
    # for riddle in all_riddles:
    #     print(riddle['id'], riddle['question'])

    # increments the total_guesses for Riddle #3 (experiment with changing the number)
    increment_riddle_column('correct_guesses', 3)
    
    # update_difficulty()


    