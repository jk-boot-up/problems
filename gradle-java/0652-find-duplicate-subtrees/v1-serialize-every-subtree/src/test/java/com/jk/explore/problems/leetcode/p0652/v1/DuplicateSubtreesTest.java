package com.jk.explore.problems.leetcode.p0652.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class DuplicateSubtreesTest {

    private final DuplicateSubtrees solution = new DuplicateSubtrees();

    private List<String> solve(Integer... v) {
        List<String> out = new ArrayList<>();
        for (TreeNode n : solution.findDuplicateSubtrees(TreeNode.of(v))) out.add(TreeNode.toList(n).toString());
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("[2, 4]", "[4]"), solve(1, 2, 3, 4, null, 2, 4, null, null, 4));
        assertEquals(List.of("[1]"), solve(2, 1, 1));
        assertEquals(List.of("[2, 3]", "[3]"), solve(2, 2, 2, 3, null, 3, null));
        assertEquals(List.of(), solve(1, 2, 3));
    }
}
