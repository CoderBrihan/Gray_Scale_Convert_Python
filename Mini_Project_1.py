import cv2

path = input("Enter file path:")

if len(path)==0 or path=="":
    print("No path selected")
else:
    image = cv2.imread(path)
    if image is None:
        print("No file exists")
    else:
        gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        isShow = input("Want to show only the picture?(t/f)")
        if isShow=='f':
            isSave = input("Want to save the picture?(t/f)")
            if isSave=='f':
                print("Process done")
            else:
                newPath = input("Enter path to store:")
                newName = input("Enter name of the file:")
                newLoc = newPath+newName
                success = cv2.imwrite(newLoc,gray)
        else:
            cv2.imshow("Gray_Image",gray)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

