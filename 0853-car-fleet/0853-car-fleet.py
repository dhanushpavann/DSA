class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = [[p,s] for p,s in zip(position,speed)]
        st = []

        for p,s in sorted(cars)[::-1]:
            t_t = (target - p)/s
            if not st or t_t > st[-1]:
                st.append(t_t)
        return len(st)