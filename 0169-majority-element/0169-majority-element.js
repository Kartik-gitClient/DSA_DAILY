/**
 * @param {number[]} nums
 * @return {number}
 */
var majorityElement = function(nums) {
    let count = 0
    let candidate = 0
    let length = nums.length

    for (let i = 0 ; i < length ; i++){
        if(count == 0){
            candidate = nums[i]
        }
        if(nums[i] == candidate){
            count ++
        }else{
            count--
        }
    }

    return candidate

    
};