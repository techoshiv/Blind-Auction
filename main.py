import art

print(art.logo)

auction={}
ans='yes'

def find_highest_bidder(auction_dictionary):
    highest_bid=0
    highest_bidder=""
    for bidder,amount in auction_dictionary.items():
        if amount>highest_bid:
            highest_bid=amount
            highest_bidder=bidder
        else:
            continue

    print(f"Highest Bidder is {highest_bidder} : Rs.{highest_bid}")



while ans=='yes':
    name=input("What's your name? ")
    price=int(input("What's your bid? Rs."))
    auction[name]=price
    ans= input("Are there others who need to bid? ").lower()
    print("\n"*20)

find_highest_bidder(auction)
