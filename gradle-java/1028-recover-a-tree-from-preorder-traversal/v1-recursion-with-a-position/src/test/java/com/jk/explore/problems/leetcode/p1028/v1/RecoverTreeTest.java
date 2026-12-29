package com.jk.explore.problems.leetcode.p1028.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RecoverTreeTest {

    private final RecoverTree solution = new RecoverTree();

    @Test
    void examples() {
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, 5, 3, 4, 6, 7)), TreeNode.toList(solution.recoverFromPreorder("1-2--3--4-5--6--7")));
        assertEquals(TreeNode.toList(TreeNode.of(1, 2, 5, 3, null, 6, null, 4, null, 7)), TreeNode.toList(solution.recoverFromPreorder("1-2--3---4-5--6---7")));
        assertEquals(TreeNode.toList(TreeNode.of(1, 401, null, 349, 88, 90)), TreeNode.toList(solution.recoverFromPreorder("1-401--349---90--88")));
        assertEquals(TreeNode.toList(TreeNode.of(9)), TreeNode.toList(solution.recoverFromPreorder("9")));
    }
}
