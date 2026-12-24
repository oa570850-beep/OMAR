import sys

import scenes_a as S

nums = [int(a) for a in sys.argv[1:]] or list(range(len(S.SC)))
for n in nums:
    S.render(n)
S.preview(nums)
print("done", len(nums), "of", len(S.SC))
