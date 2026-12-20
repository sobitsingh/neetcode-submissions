class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = []
        prod = 1
        count_zero = 0
        for num in nums:
            if num !=0:
                prod *=num
            else:
                count_zero +=1
        
        if count_zero == 0:
            for num in nums:
                product.append(int(prod/num))
        elif count_zero == 1:
            for num in nums:
                if num == 0:
                    product.append(prod)
                else:
                    product.append(0)
        else:
            product = [0] * len(nums)
        
        return product
        