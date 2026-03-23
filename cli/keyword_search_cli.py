#!/usr/bin/env python3

import argparse
import json
import string
movies_path = "data/movies.json"

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")
            
            with open(movies_path, "r") as f:
                movies = json.load(f)
                
            counter = 0
            arg_tokens = tokenize_string(args.query)
            for movie in movies["movies"]:
                movie_title_tokens = tokenize_string(movie["title"])
                if any(q_word in m_word for q_word in arg_tokens for m_word in movie_title_tokens):
                    print(f"{counter + 1}. {movie['title']}")
                    counter += 1
                    if counter > 5 : break
        case _:
            parser.print_help()

def tokenize_string(movie):
    movie_title = movie.lower().translate( str.maketrans("","",string.punctuation))
    tokens = []
    for token in movie_title.split():
        if token:
            tokens.append(token)
    return tokens



if __name__ == "__main__":
    main()