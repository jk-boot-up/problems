package com.jk.explore.problems.leetcode.p0968.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BinaryTreeCamerasTest {

    private final BinaryTreeCameras solution = new BinaryTreeCameras();

    @Test
    void examples() {
        assertEquals(1, solution.minCameraCover(TreeNode.of(0, 0, null, 0, 0)));
        assertEquals(2, solution.minCameraCover(TreeNode.of(0, 0, null, 0, null, 0, null, null, 0)));
        assertEquals(1, solution.minCameraCover(TreeNode.of(0)));
        assertEquals(2, solution.minCameraCover(TreeNode.of(0, 0, 0, 0, 0, 0, 0)));
    }
}
