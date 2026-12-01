import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        # Global timestamp to track the order of tweets
        self.time = 0
        # userId -> list of (time, tweetId)
        self.tweets = defaultdict(list)
        # userId -> set of followeeIds
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        # Store the tweet with its timestamp
        self.tweets[userId].append((self.time, tweetId))
        
    def getNewsFeed(self, userId: int) -> List[int]:
        # Max-heap to get the most recent tweets (store negative time for max-heap)
        # We only need to consider the last 10 tweets of each user
        heap = []
        
        # Helper function to add tweets to the heap
        def add_tweets(u_id):
            # Get the last 10 tweets of the user
            for i in range(len(self.tweets[u_id]) - 1, max(-1, len(self.tweets[u_id]) - 11), -1):
                t, t_id = self.tweets[u_id][i]
                heapq.heappush(heap, (-t, t_id))
                
        # Add the user's own tweets
        add_tweets(userId)
        
        # Add tweets from followed users
        for followeeId in self.following[userId]:
            add_tweets(followeeId)
            
        # Extract the top 10 most recent tweets
        result = []
        while heap and len(result) < 10:
            _, t_id = heapq.heappop(heap)
            result.append(t_id)
            
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        # A user cannot follow themselves
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)