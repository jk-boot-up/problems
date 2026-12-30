package com.jk.explore.problems.leetcode.p1948.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class DuplicateFoldersTest {

    private Set<List<String>> kept(String... paths) {
        List<List<String>> in = new ArrayList<>();
        for (String p : paths) in.add(List.of(p.split("/")));
        return new HashSet<>(new DuplicateFolders().deleteDuplicateFolder(in));
    }

    @Test
    void examples() {
        assertEquals(Set.of(List.of("d"), List.of("d", "a")), kept("a", "c", "d", "a/b", "c/b", "d/a"));
        assertEquals(Set.of(List.of("c"), List.of("c", "b"), List.of("a"), List.of("a", "b")), kept("a", "c", "a/b", "c/b", "a/b/x", "a/b/x/y", "w", "w/y"));
        assertEquals(4, kept("a/b", "c/d", "c", "a").size());
    }
}
