from __future__ import annotations


class Study:
    def __init__(self, mtk_nr: int, first_name: str, last_name: str):
        self.mtk_nr = mtk_nr
        self.first_name = first_name
        self.last_name = last_name

    def mtk_nr(self) -> int:
        return self.mtk_nr

    def first_name(self) -> str:
        return self.first_name

    def last_name(self) -> str:
        return self.last_name

    def __str__(self) -> str:
        return "[" + str(self.mtk_nr) + " " + self.first_name + " " + self.last_name + "]"


class BinaryTree:
    def __init__(self, study):
        self.study = study
        self.left = None
        self.right = None

    def study(self) -> Study:
        return self.study

    def left(self) -> BinaryTree | None:
        return self.left

    def right(self) -> BinaryTree | None:
        return self.right

    def append(self, study: Study):
        current_tree: BinaryTree = self
        while current_tree:
            if current_tree.study.mtk_nr > study.mtk_nr:
                if current_tree.left is None:
                    current_tree.left = BinaryTree(study)
                    return
                else:
                    current_tree = current_tree.left
            else:
                if current_tree.right is None:
                    current_tree.right = BinaryTree(study)
                    return
                else:
                    current_tree = current_tree.right

    def contains(self, study: Study) -> bool:
        if self.study.mtk_nr == study.mtk_nr:
            return True
        if study.mtk_nr < self.study.mtk_nr:
            return self.left.contains(study)
        if study.mtk_nr >= self.study.mtk_nr:
            return self.right.contains(study)
        return False

    def depth(self) -> int:
        if self.left is None and self.right is None:
            return 1
        if self.left is None:
            return 1 + self.right.depth()
        if self.right is None:
            return 1 + self.left.depth()
        return 1 + max(self.left.depth(), self.right.depth())

    def print_visual(self, depth: int = 0):
        for i in range(0, depth):
            print("\t", end="")
        print(self.study)
        if self.left is not None:
            self.left.print_visual(depth + 1)
        if self.right is not None:
            self.right.print_visual(depth + 1)


if __name__ == '__main__':
    study0 = Study(0, "yunk", "weinmann")
    study1 = Study(1, "yannick", "weber")
    study2 = Study(2, "max", "mustermann")
    study3 = Study(3, "must", "maxermann")
    study4 = Study(4, "bin", "birmbaum")
    study5 = Study(5, "alice", "armhalter")
    study6 = Study(6, "karli", "kater")

    # snippet: appends
    myTree = BinaryTree(study0)
    myTree.append(study1)
    myTree.append(study2)
    myTree.append(study3)
    myTree.append(study4)
    myTree.append(study5)
    myTree.append(study6)
    # snippet: /appends

    print(myTree.contains(study6))

    myTree.print_visual()
