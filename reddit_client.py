import praw

reddit = praw.Reddit(
    client_id="YOUR_ID",
    client_secret="YOUR_SECRET",
    user_agent="smartgarage_dev_test"
)

for post in reddit.subreddit("cars").hot(limit=5):
    print(post.title)
