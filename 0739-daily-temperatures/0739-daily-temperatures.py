class Solution:
    def dailyTemperatures(self, temp: list[int]) -> list[int]:
        st=[]
        res=[0] * len(temp)
        # for i in range(len(temp)):
        #     while st and temp[i] > temp[st[-1]]:
        #         index = st.pop()
        #         res[index] = i - index
        #     st.append(i)
        # return res

        for i,tempp in enumerate(temp):
            while st and temp[st[-1]] < tempp:
                index =st.pop()
                res[index] = i - index
            st.append(i)
        return res