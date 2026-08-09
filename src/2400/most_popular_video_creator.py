from collections import defaultdict
class Solution:
    def mostPopularCreator(self, creators: List[str], ids: List[str], views: List[int]) -> List[List[str]]:
        
        n = len(views)
        creator_n_view = defaultdict(int)
        creator_view = dict()
        for i, view in enumerate(views):
            creator_n_view[creators[i]] += views[i]
            
            cand = (-views[i], ids[i])
            
            if creators[i] in creator_view:
                creator_view[creators[i]] = min(cand, creator_view[creators[i]])
                #if cand < creator_view[creators[i]]:
                #    creator_view[creators[i]] = cand
            else:
                creator_view[creators[i]] = cand
        
        maxi = max(creator_n_view.values())

        result = []
        for creator, n_view in creator_n_view.items():
            if n_view == maxi:
                result.append([creator, creator_view[creator][1]])
        
        return result
