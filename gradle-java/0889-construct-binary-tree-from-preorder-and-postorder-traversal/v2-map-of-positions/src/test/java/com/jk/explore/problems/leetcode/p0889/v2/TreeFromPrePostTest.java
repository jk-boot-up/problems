package com.jk.explore.problems.leetcode.p0889.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class TreeFromPrePostTest {

    private final TreeFromPrePost solution = new TreeFromPrePost();

    private void orders(TreeNode n, List<Integer> pre, List<Integer> post) {
        if (n == null) return;
        pre.add(n.val);
        orders(n.left, pre, post);
        orders(n.right, pre, post);
        post.add(n.val);
    }

    private void check(int[] pre, int[] post) {
        List<Integer> a = new ArrayList<>(), b = new ArrayList<>();
        orders(solution.constructFromPrePost(pre, post), a, b);
        assertArrayEquals(pre, a.stream().mapToInt(x -> x).toArray());
        assertArrayEquals(post, b.stream().mapToInt(x -> x).toArray());
    }

    @Test
    void examples() {
        check(new int[]{1, 2, 4, 5, 3, 6, 7}, new int[]{4, 5, 2, 6, 7, 3, 1});
        check(new int[]{1}, new int[]{1});
        check(new int[]{2, 1, 3}, new int[]{3, 1, 2});
        check(new int[]{1, 2, 3, 4, 5}, new int[]{3, 4, 2, 5, 1});
    }
}
