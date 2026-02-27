import argparse
from User import UserManager

def create_user(args):
    UserManager.create_user(args.name, args.age)
    
    
def main():
    # initialize agument parser
    
    parser = argparse.ArgumentParser(description="/user Management CLI")
    
    # create subparsers
    subparsers = parser.add_subparsers(help="Available Commands", dest="command")
    
    # creating each command adding them to the subparser
    create_parser = subparsers.add_parser('create', help="Creating a new user")
    create_parser.add_argument('name', type=str, help="Name of the user")
    create_parser.add_argument('age', type=int, help="Age of the user")

    create_parser.set_defaults(func=create_user)
    
    # parse arguments  and calling the app functions
    args = parser.parse_args()
    if args.command:
        args.func(args)
    else:
        print("No command provided. Use --help to check available options")
    

if __name__ == "__main__":
    main()