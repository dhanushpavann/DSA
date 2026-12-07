class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        # cars = [[p,s] for p,s in zip(position,speed)]
        cars = sorted(zip(position,speed),reverse = True)
        st = []

        for p,s in cars:
            t_t = (target - p)/s
            if not st or t_t > st[-1]:
                st.append(t_t)
        return len(st)