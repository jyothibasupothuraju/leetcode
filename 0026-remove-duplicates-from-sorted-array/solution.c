int removeDuplicates(int* nums, int numsSize) {
    if (numsSize == 0) return 0;

    int k = 1;  // First element is always unique

    for (int i = 1; i < numsSize; i++) {
        if (nums[i] != nums[k - 1]) {  // Found a new unique element
            nums[k] = nums[i];          // Place it at position k
            k++;
        }
    }

    return k;

}
