height=[1,8,6,2,5,4,8,3,7]
m=0
left=0
right=len(height)-1
class Solution(object):
    def maxArea(self, height):

        while(left<right):

          a=min(height[left],height[right]*(right-left))
          m=max(m,a)

          if(height[left]>=height[right]):
           right=right-1
          else:
           left=left+1
print(m)


while(left<right):
    a=min(height[left],height[right]*(right-left))
    m=max(m,a)

    if(height[left]>=height[right]):
        right=right-1
    else:
        left=left+1
print(m)



