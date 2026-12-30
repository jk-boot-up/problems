package com.jk.explore.problems.leetcode.p1233.v2;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class RemoveSubFolders {

    public List<String> removeSubfolders(String[] folder) {
        String[] sorted = folder.clone();
        Arrays.sort(sorted);
        List<String> out = new ArrayList<>();
        for (String f : sorted) if (out.isEmpty() || !f.startsWith(out.getLast() + "/")) out.add(f);
        return out;
    }
}
