
let arr=[1,2,4,7,8,5,2,4,0]
function BobbleSort(arr) {
    let n = arr.length;
    for (let i = 0; i <= n; i++){
        for (let j = 0; j < n - i - 1; j++){
            if (arr[j]>arr[j+1]) {
                let temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
    return arr;
}
console.log(BobbleSort(arr))