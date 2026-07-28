import math
class Utils:

    def get_steering_angle(self,result):
        if len(result.hand_landmarks) == 2:
            left_wrist = None
            right_wrist = None

            for i in range(len(result.hand_landmarks)):

                hand = result.hand_landmarks[i]
                hand_type = result.handedness[i][0].category_name

                if hand_type == "Left":
                    left_wrist = hand[0]

                elif hand_type == "Right":
                    right_wrist = hand[0]

            if left_wrist and right_wrist:
                diff = right_wrist.y - left_wrist.y
                distance = math.hypot(
                    left_wrist.x - right_wrist.x,
                    left_wrist.y - right_wrist.y
                )
                return diff, distance
        
        return None, None

    