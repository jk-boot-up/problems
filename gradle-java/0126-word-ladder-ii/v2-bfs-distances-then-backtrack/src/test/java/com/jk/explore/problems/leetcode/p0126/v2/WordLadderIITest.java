package com.jk.explore.problems.leetcode.p0126.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

class WordLadderIITest {

    private final WordLadderII solution = new WordLadderII();

    @Test
    void examples() {
        assertEquals(Set.of(List.of("hit", "hot", "dot", "dog", "cog"), List.of("hit", "hot", "lot", "log", "cog")),
                Set.copyOf(solution.findLadders("hit", "cog", List.of("hot", "dot", "dog", "lot", "log", "cog"))));
        assertEquals(List.of(), solution.findLadders("hit", "cog", List.of("hot", "dot", "dog", "lot", "log")));
        assertEquals(List.of(List.of("a", "c")), solution.findLadders("a", "c", List.of("a", "b", "c")));
    }
}
