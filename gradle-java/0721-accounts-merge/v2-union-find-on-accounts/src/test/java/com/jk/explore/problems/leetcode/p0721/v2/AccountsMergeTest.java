package com.jk.explore.problems.leetcode.p0721.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class AccountsMergeTest {

    private final AccountsMerge solution = new AccountsMerge();

    private Set<List<String>> merged(List<List<String>> accounts) {
        return new HashSet<>(solution.accountsMerge(accounts));
    }

    @Test
    void examples() {
        assertEquals(Set.of(List.of("John", "john00@m", "john_ny@m", "johnsmith@m"), List.of("Mary", "mary@m"), List.of("John", "bravo@m")),
                merged(List.of(List.of("John", "johnsmith@m", "john_ny@m"), List.of("John", "johnsmith@m", "john00@m"), List.of("Mary", "mary@m"), List.of("John", "bravo@m"))));
        assertEquals(Set.of(List.of("A", "a", "b", "c", "d")), merged(List.of(List.of("A", "a", "b"), List.of("A", "c", "d"), List.of("A", "b", "c"))));
    }
}
