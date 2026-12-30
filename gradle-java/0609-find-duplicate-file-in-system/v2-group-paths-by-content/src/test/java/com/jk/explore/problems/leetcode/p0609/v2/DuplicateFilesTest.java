package com.jk.explore.problems.leetcode.p0609.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.Comparator;
import java.util.List;
import java.util.Set;
import java.util.TreeSet;

import static org.junit.jupiter.api.Assertions.*;

class DuplicateFilesTest {

    private final DuplicateFiles solution = new DuplicateFiles();

    private Set<Set<String>> solve(String... p) {
        Set<Set<String>> out = new TreeSet<>(Comparator.comparing(Object::toString));
        for (List<String> g : solution.findDuplicate(p)) out.add(new TreeSet<>(g));
        return out;
    }

    @Test
    void examples() {
        assertEquals("[[root/4.txt, root/a/2.txt, root/c/d/4.txt], [root/a/1.txt, root/c/3.txt]]", solve("root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)", "root 4.txt(efgh)").toString());
        assertEquals("[]", solve("root/a 1.txt(x)", "root/b 1.txt(y)").toString());
    }
}
