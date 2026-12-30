package com.jk.explore.problems.leetcode.p1233.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class RemoveSubFoldersTest {

    private final RemoveSubFolders solution = new RemoveSubFolders();

    private List<String> solve(String... f) {
        List<String> out = new ArrayList<>(solution.removeSubfolders(f));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("/a", "/c/d", "/c/f"), solve("/a", "/a/b", "/c/d", "/c/d/e", "/c/f"));
        assertEquals(List.of("/a"), solve("/a", "/a/b/c", "/a/b/d"));
        assertEquals(List.of("/a/b/c", "/a/b/ca", "/a/b/d"), solve("/a/b/c", "/a/b/ca", "/a/b/d"));
    }
}
