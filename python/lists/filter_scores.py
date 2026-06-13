

def filter_scores(scores):
    qualified_scores = []
    for  score in scores:
        if score >= 50:
            qualified_scores.append(score)

    print ("Qualified Scores are ",  qualified_scores) 



scores = [85, 45, 92, 30, 78, 20]

filter_scores(scores)
