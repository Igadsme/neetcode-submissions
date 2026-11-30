from collections import defaultdict
import heapq
from typing import List


class Twitter:
    def __init__(self):
        self.time = 0
        self.follow_map: dict[int, set[int]] = defaultdict(set)
        self.tweet_map: dict[int, list[tuple[int, int]]] = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_map[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feed: List[int] = []
        min_heap: list[tuple[int, int, int, int]] = []

        sources = set(self.follow_map[userId])
        sources.add(userId)

        for uid in sources:
            tweets = self.tweet_map[uid]
            if tweets:
                idx = len(tweets) - 1
                ts, tid = tweets[idx]
                heapq.heappush(min_heap, (-ts, tid, uid, idx))

        while min_heap and len(feed) < 10:
            _, tid, uid, idx = heapq.heappop(min_heap)
            feed.append(tid)
            if idx > 0:
                next_idx = idx - 1
                ts, next_tid = self.tweet_map[uid][next_idx]
                heapq.heappush(min_heap, (-ts, next_tid, uid, next_idx))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].discard(followeeId)
        
