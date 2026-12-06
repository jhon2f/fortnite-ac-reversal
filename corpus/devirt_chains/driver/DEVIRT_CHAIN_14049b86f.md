# Devirtualized pseudocode — chain driver_14049b86f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b86f` |
| seed | `0x43cc75d34d5f889e` |
| insns_emulated | `1165` |
| expected_insns | `929` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1046 |
| raw mem_writes | 1364 |
| stmts after lifting | 2410 |
| constant-only writes before fold | 1550 |
| constant-only writes after fold  | 1550 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 909 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc807bd909910eead
   r13 = 0x20
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3944 - v3957)
    t2 = (v3900 * v2051)
    t3 = (v4639 ^ v4637)
    t4 = (v4641 * v4637)
    t5 = (v4652 >> 0x3c)
    t6 = (v4661 >> 0x20)
    t7 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
    t8 = (v4679 ^ v4677)
    t9 = (v4681 * v4677)
   t10 = (v4692 >> 0x3c)
   t11 = (v4701 >> 0x20)
   t12 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t13 = (v4670 ^ v4648)
   t14 = (v4717 * v4637)
   t15 = (v4710 ^ v4688)
   t16 = (v4728 * v4677)
   t17 = (v4724 ^ v4735)
   t18 = (v4746 ^ v4739)
   t19 = (v4757 ^ v4755)
   t20 = (v4759 * v4755)
   t21 = (v4770 >> 0x3c)
   t22 = (v4779 >> 0x20)
   t23 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t24 = (v4788 ^ v4766)
   t25 = (v4795 * v4755)
   t26 = (v4802 ^ v4735)
   t27 = (v4813 ^ v4806)
   t28 = (v4815 | v4748)
   t29 = concat(extract<63:8>(v4766), ((v4865 == 1) ? 0x1 : 0x0))
   t30 = (v4871 ^ v4869)
   t31 = (v4873 * v4869)
   t32 = (v4884 >> 0x3c)
   t33 = (v4893 >> 0x20)
   t34 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t35 = (v4902 ^ v4880)
   t36 = (v4909 * v4869)
   t37 = (v4916 ^ v4735)
   t38 = concat(0x0, ((v4942 == 1) ? 0x1 : 0x0))
   t39 = (v4434 ^ v4970)
   t40 = (v4972 * v4970)
   t41 = (v4983 >> 0x3c)
   t42 = (v4992 >> 0x20)
   t43 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t44 = (v5001 ^ v4979)
   t45 = (v5008 * v4970)
   t46 = (v5015 ^ v4735)
   t47 = (v5019 - v5026)
   t48 = (v5047 + v5039)
   t49 = (v5157 ^ v5153)
   t50 = (v5159 * v5153)
   t51 = (v5170 >> 0x3c)
   t52 = (v5179 >> 0x20)
   t53 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t54 = (v5188 ^ v5166)
   t55 = (v5204 ^ v5202)
   t56 = (v5206 * v5202)
   t57 = (v5217 >> 0x3c)
   t58 = (v5226 >> 0x20)
   t59 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t60 = (v5195 * v5153)
   t61 = (v5235 ^ v5213)
   t62 = (v5246 * v5202)
   t63 = (v5242 ^ v5253)
   t64 = (v5266 ^ v5264)
   t65 = (v5268 * v5264)
   t66 = (v5279 >> 0x3c)
   t67 = (v5288 >> 0x20)
   t68 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t69 = (v5304 ^ v5257)
   t70 = (v5297 ^ v5275)
   t71 = (v5313 * v5264)
   t72 = (v5320 ^ v5253)
   t73 = (v5331 ^ v5324)
   t74 = (v5333 | v5306)
   t75 = (v5349 ^ v5347)
   t76 = (v5351 * v5347)
   t77 = (v5362 >> 0x3c)
   t78 = (v5371 >> 0x20)
   t79 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
   t80 = (v5380 ^ v5358)
   t81 = (v5387 * v5347)
   t82 = (v5394 ^ v5253)
   t83 = (v5405 ^ v5398)
   t84 = (v5407 | v5340)
   t85 = concat(0x0, ((v5465 == 1) ? 0x1 : 0x0))
   t86 = (v5488 & v5486)
   t87 = (v5497 & v5486)
   t88 = (v4159 >> 0x24)
   t89 = zext<?>(v5530)
   t90 = (v5531 << 0x24)
   t91 = (v5539 | v5499)
   t92 = (v5555 ^ v5553)
   t93 = (v5557 * v5553)
   t94 = (v5568 >> 0x3c)
   t95 = (v5577 >> 0x20)
   t96 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t97 = (v5586 ^ v5564)
   t98 = (v5602 ^ v5600)
   t99 = (v5604 * v5600)
  t100 = (v5615 >> 0x3c)
  t101 = (v5624 >> 0x20)
  t102 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t103 = (v5593 * v5553)
  t104 = (v5633 ^ v5611)
  t105 = (v5644 * v5600)
  t106 = (v5651 ^ v5640)
  t107 = concat(0x0, ((v5677 == 1) ? 0x1 : 0x0))
  t108 = (v5683 ^ v5681)
  t109 = (v5685 * v5681)
  t110 = (v5696 >> 0x3c)
  t111 = (v5705 >> 0x20)
  t112 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
  t113 = zext<?>(v5721)
  t114 = (v5714 ^ v5692)
  t115 = (v5729 * v5681)
  t116 = (v5736 ^ v5640)
  t117 = concat(0x0, ((v5762 == 1) ? 0x1 : 0x0))
  t118 = (v5768 ^ v5766)
  t119 = (v5770 * v5766)
  t120 = (v5781 >> 0x3c)
  t121 = (v5790 >> 0x20)
  t122 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
  t123 = (v5799 ^ v5777)
  t124 = (v5806 * v5766)
  t125 = (v5813 ^ v5640)
  t126 = concat(0x0, ((v5839 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5843)
  t128 = zext<?>(v5851)
  t129 = (v5546 ^ v5859)
  t130 = (v5861 * v5859)
  t131 = (v5872 >> 0x3c)
  t132 = (v5881 >> 0x20)
  t133 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
  t134 = zext<?>(v5897)
  t135 = (v5890 ^ v5868)
  t136 = (v5923 * v5859)
  t137 = (v5930 ^ v5640)
  t138 = (v6095 + v5934)
  t139 = (v5934 - v5943)
  t140 = (v6150 + v6142)
  t141 = (v6260 & v4395)
  t142 = (v6343 - v6336)
  t143 = (v6373 - v6357)
  t144 = (v6230 + v6383)
  t145 = -(v6357)
  t146 = (v6718 >> 0x28)
  t147 = (v6741 - v6720)
  t148 = (v6983 - v6720)
  t149 = (v7083 * v7085)
  t150 = (v7099 * v7097)
  t151 = (v7101 + v7087)
  t152 = (v7093 * v7081)
  t153 = (v7117 * v7085)
  t154 = (v7119 + v7113)
  t155 = (v7085 * v7097)
  t156 = (v7135 + v7113)
  t157 = (v7193 - v6696)
  t158 = (v7203 + v7195)
  t159 = (v7634 << 0x28)
  t160 = (v7697 | v7638)
  t161 = (0x20 + v7704)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v3944)
  t247 = extract<55:48>(v3944)
  t248 = extract<47:40>(v3944)
  t249 = extract<39:32>(v3944)
  t250 = extract<31:24>(v3944)
  t251 = extract<23:16>(v3944)
  t252 = extract<15:8>(v3944)
  t253 = extract<63:56>(v4382)
  t254 = extract<55:48>(v4382)
  t255 = extract<47:40>(v4382)
  t256 = extract<39:32>(v4382)
  t257 = extract<31:24>(v4382)
  t258 = extract<23:16>(v4382)
  t259 = extract<15:8>(v4382)
  t260 = extract<63:56>(v4395)
  t261 = extract<55:48>(v4395)
  t262 = extract<47:40>(v4395)
  t263 = extract<39:32>(v4395)
  t264 = extract<31:24>(v4395)
  t265 = extract<23:16>(v4395)
  t266 = extract<15:8>(v4395)
  t267 = extract<63:56>(v4408)
  t268 = extract<55:48>(v4408)
  t269 = extract<47:40>(v4408)
  t270 = extract<39:32>(v4408)
  t271 = extract<31:24>(v4408)
  t272 = extract<23:16>(v4408)
  t273 = extract<15:8>(v4408)
  t274 = extract<63:56>(v4421)
  t275 = extract<55:48>(v4421)
  t276 = extract<47:40>(v4421)
  t277 = extract<39:32>(v4421)
  t278 = extract<31:24>(v4421)
  t279 = extract<23:16>(v4421)
  t280 = extract<15:8>(v4421)
  t281 = extract<63:56>(v4436)
  t282 = extract<55:48>(v4436)
  t283 = extract<47:40>(v4436)
  t284 = extract<39:32>(v4436)
  t285 = extract<31:24>(v4436)
  t286 = extract<23:16>(v4436)
  t287 = extract<15:8>(v4436)
  t288 = (v4927 - v4934)
  t289 = extract<31:0>(v5515)
  t290 = (v5655 - v5662)
  t291 = (extract<31:0>(v5679) & 0x3326eac)
  t292 = (v5740 - v5747)
  t293 = (v5817 - v5824)
  t294 = (extract<31:0>(v5841) & extract<31:0>(v5764))
  t295 = (v5843 & v5721)
  t296 = (extract<31:0>(v5484) | v5851)
  t297 = extract<63:56>(v6103)
  t298 = extract<55:48>(v6103)
  t299 = extract<47:40>(v6103)
  t300 = extract<39:32>(v6103)
  t301 = extract<31:24>(v6103)
  t302 = extract<23:16>(v6103)
  t303 = extract<15:8>(v6103)
  t304 = extract<63:56>(v6642)
  t305 = extract<55:48>(v6642)
  t306 = extract<47:40>(v6642)
  t307 = extract<39:32>(v6642)
  t308 = extract<31:24>(v6642)
  t309 = extract<23:16>(v6642)
  t310 = extract<15:8>(v6642)
  t311 = extract<63:56>(v6773)
  t312 = extract<55:48>(v6773)
  t313 = extract<47:40>(v6773)
  t314 = extract<39:32>(v6773)
  t315 = extract<31:24>(v6773)
  t316 = extract<23:16>(v6773)
  t317 = extract<15:8>(v6773)
  t318 = extract<63:56>(v6999)
  t319 = extract<55:48>(v6999)
  t320 = extract<47:40>(v6999)
  t321 = extract<39:32>(v6999)
  t322 = extract<31:24>(v6999)
  t323 = extract<23:16>(v6999)
  t324 = extract<15:8>(v6999)
  t325 = extract<63:56>(v7066)
  t326 = extract<55:48>(v7066)
  t327 = extract<47:40>(v7066)
  t328 = extract<39:32>(v7066)
  t329 = extract<31:24>(v7066)
  t330 = extract<23:16>(v7066)
  t331 = extract<15:8>(v7066)
  t332 = extract<63:56>(v7174)
  t333 = extract<55:48>(v7174)
  t334 = extract<47:40>(v7174)
  t335 = extract<39:32>(v7174)
  t336 = extract<31:24>(v7174)
  t337 = extract<23:16>(v7174)
  t338 = extract<15:8>(v7174)
  t339 = extract<63:56>(v7512)
  t340 = extract<55:48>(v7512)
  t341 = extract<47:40>(v7512)
  t342 = extract<39:32>(v7512)
  t343 = extract<31:24>(v7512)
  t344 = extract<23:16>(v7512)
  t345 = extract<15:8>(v7512)
  t346 = extract<63:56>(v7488)
  t347 = extract<55:48>(v7488)
  t348 = extract<47:40>(v7488)
  t349 = extract<39:32>(v7488)
  t350 = extract<31:24>(v7488)
  t351 = extract<23:16>(v7488)
  t352 = extract<15:8>(v7488)
  t353 = extract<63:56>(v7496)
  t354 = extract<55:48>(v7496)
  t355 = extract<47:40>(v7496)
  t356 = extract<39:32>(v7496)
  t357 = extract<31:24>(v7496)
  t358 = extract<23:16>(v7496)
  t359 = extract<15:8>(v7496)
  t360 = extract<63:56>(v7528)
  t361 = extract<55:48>(v7528)
  t362 = extract<47:40>(v7528)
  t363 = extract<39:32>(v7528)
  t364 = extract<31:24>(v7528)
  t365 = extract<23:16>(v7528)
  t366 = extract<15:8>(v7528)
  t367 = extract<63:56>(v7526)
  t368 = extract<55:48>(v7526)
  t369 = extract<47:40>(v7526)
  t370 = extract<39:32>(v7526)
  t371 = extract<31:24>(v7526)
  t372 = extract<23:16>(v7526)
  t373 = extract<15:8>(v7526)
  t374 = extract<63:56>(v7510)
  t375 = extract<55:48>(v7510)
  t376 = extract<47:40>(v7510)
  t377 = extract<39:32>(v7510)
  t378 = extract<31:24>(v7510)
  t379 = extract<23:16>(v7510)
  t380 = extract<15:8>(v7510)
  t381 = extract<63:56>(v7704)
  t382 = extract<55:48>(v7704)
  t383 = extract<47:40>(v7704)
  t384 = extract<39:32>(v7704)
  t385 = extract<31:24>(v7704)
  t386 = extract<23:16>(v7704)
  t387 = extract<15:8>(v7704)
  t388 = extract<63:56>(v7518)
  t389 = extract<55:48>(v7518)
  t390 = extract<47:40>(v7518)
  t391 = extract<39:32>(v7518)
  t392 = extract<31:24>(v7518)
  t393 = extract<23:16>(v7518)
  t394 = extract<15:8>(v7518)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e735f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14056ba5a: mov rbp, rsp
    rbp = v2796;

    // 0x14056ba64: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14056ba6c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14056ba74: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x14056bab1: mov rdi, r14
    rdi = v2861;

    // 0x14056bab4: xor rdi, rsi
    rdi = v2863;

    // 0x14056babb: mov rcx, rdi
    rcx = v2874;

    // 0x14056bac2: mov r11, rdi
    r11 = v2874;

    // 0x14056bad9: mov r8, r14
    r8 = v2861;

    // 0x14056badc: xor r8, rdi
    r8 = v2910;

    // 0x14056bae3: mov rcx, r8
    rcx = v2921;

    // 0x14056baea: mov r9, r8
    r9 = v2921;

    // 0x14056bb25: mov r8, r14
    r8 = v2861;

    // 0x14056bb28: xor r8, rsi
    r8 = v3001;

    // 0x14056bb2f: mov rcx, r8
    rcx = v3012;

    // 0x14056bb36: mov r9, r8
    r9 = v3012;

    // 0x14056bb63: or rcx, rdi
    rcx = v2981;

    // 0x14056bb74: mov r8, r14
    r8 = v2861;

    // 0x14056bb77: xor r8, rdi
    r8 = v3104;

    // 0x14056bb7e: mov rcx, r8
    rcx = v3115;

    // 0x14056bb85: mov r9, r8
    r9 = v3115;

    // 0x14056bbc4: imul rax, rcx
    rax = v2853;

    // 0x14056bc03: mov rdi, r15
    rdi = v2824;

    // 0x14056bc0a: add rcx, rdx
    rcx = v3289;

    // 0x14056bc28: mov r8, rsi
    r8 = v3338;

    // 0x14056bc3c: sub r15, rdx
    r15 = v3363;

    // 0x14056bc43: mov rcx, r10
    rcx = v2820;

    // 0x14056bc54: mov rax, rcx
    rax = v3392;

    // 0x14056bc5a: mov rsi, rax
    rsi = v3403;

    // 0x14056bc64: add rcx, rdx
    rcx = v3404;

    // 0x14056bc85: mov r10, rdx
    r10 = v3438;

    // 0x14056bc95: add rax, rsi
    rax = v3408;

    // 0x14056bcc4: mov rcx, rax
    rcx = v3453;

    // 0x14056bccb: mov rbx, rax
    rbx = v3453;

    // 0x14056bd0e: mov rdx, rax
    rdx = v3453;

    // 0x14056bd79: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x14056bd80: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14056bd8f: mov rax, rdx
    rax = v3806;

    // 0x14056bdb4: add rsi, rcx
    rsi = v3869;

    // 0x14056bde3: mov r9, rcx
    r9 = v3924;

    // 0x14056bded: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14056bdfd: sub rdx, rdi
    rdx = t1;

    // 0x14056be0a: mov r10, rdi
    r10 = v3969;

    // 0x14056be17: xor r14, rdi
    r14 = v3979;

    // 0x14056be1e: mov rcx, r14
    rcx = v3988;

    // 0x14056be25: mov r8, r14
    r8 = v3988;

    // 0x14056be33: add rdx, r10
    rdx = v3977;

    // 0x14056be57: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2820;

    // 0x14056be5b: mov r8, rbx
    r8 = v4059;

    // 0x14056be5e: xor r8, rdi
    r8 = v4057;

    // 0x14056be65: mov rcx, r8
    rcx = v4070;

    // 0x14056be6c: mov r9, r8
    r9 = v4070;

    // 0x14056be83: mov r11, rbx
    r11 = v4059;

    // 0x14056be86: mov r14, rbx
    r14 = v4059;

    // 0x14056be89: xor r11, r8
    r11 = v4106;

    // 0x14056be90: mov rcx, r11
    rcx = v4119;

    // 0x14056be97: mov rbx, r11
    rbx = v4119;

    // 0x14056bea8: imul rax, qword ptr [r12 + 0xe8]
    rax = t2;

    // 0x14056bebe: imul r10, qword ptr [rbp - 0x88]
    r10 = v4049;

    // 0x14056beec: mov r11, r14
    r11 = v4110;

    // 0x14056beef: xor r11, r8
    r11 = v4222;

    // 0x14056bef6: mov rcx, r11
    rcx = v4233;

    // 0x14056befd: mov rbx, r11
    rbx = v4233;

    // 0x14056bf3e: mov r11, r14
    r11 = v4110;

    // 0x14056bf41: mov r13, r14
    r13 = v4110;

    // 0x14056bf44: xor r11, r8
    r11 = v4325;

    // 0x14056bf4b: mov rcx, r11
    rcx = v4338;

    // 0x14056bf52: mov r14, r11
    r14 = v4338;

    // 0x14056bf5c: mov rcx, r12
    rcx = v3824;

    // 0x14056bf5f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14056bf67: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14056bf73: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14056bf7f: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14056bf8e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14056bf9d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14056bfa5: mov r12, qword ptr [r12 + 0x170]
    r12 = v2049;

    // 0x14056bfb4: mov r12, qword ptr [rcx + 0x198]
    r12 = v2729;

    // 0x14056bfc2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3291;

    // 0x14056bff8: mov rdx, rcx
    rdx = v4527;

    // 0x14056c009: mov r11, r13
    r11 = v4329;

    // 0x14056c00c: xor r11, rsi
    r11 = v4547;

    // 0x14056c013: mov rcx, r11
    rcx = v4558;

    // 0x14056c01a: mov r13, r11
    r13 = v4558;

    // 0x14056c02e: mov rcx, r13
    rcx = v4598;

    // 0x14056c045: add r9, r10
    r9 = v4182;

    // 0x14056c052: mov rbx, rdi
    rbx = v4434;

    // 0x14056c055: xor rbx, r11
    rbx = t3;

    // 0x14056c058: imul rbx, r11
    rbx = t4;

    // 0x14056c05c: mov rcx, rbx
    rcx = v4648;

    // 0x14056c05f: shr rcx, 0x3c
    rcx = t5;

    // 0x14056c063: mov r10, rbx
    r10 = v4648;

    // 0x14056c066: shr r10, 0x20
    r10 = t6;

    // 0x14056c06a: shr r10, cl
    r10 = t7;

    // 0x14056c077: mov r15, rdi
    r15 = v4434;

    // 0x14056c07a: xor r15, r14
    r15 = t8;

    // 0x14056c07d: imul r15, r14
    r15 = t9;

    // 0x14056c081: mov rcx, r15
    rcx = v4688;

    // 0x14056c084: shr rcx, 0x3c
    rcx = t10;

    // 0x14056c088: mov rsi, r15
    rsi = v4688;

    // 0x14056c08b: shr rsi, 0x20
    rsi = t11;

    // 0x14056c08f: shr rsi, cl
    rsi = t12;

    // 0x14056c092: xor r10, rbx
    r10 = t13;

    // 0x14056c095: imul r10, r11
    r10 = t14;

    // 0x14056c099: xor rsi, r15
    rsi = t15;

    // 0x14056c09c: imul rsi, r14
    rsi = t16;

    // 0x14056c0a0: xor r10, rsi
    r10 = t17;

    // 0x14056c0ad: xor r11, r10
    r11 = t18;

    // 0x14056c0ba: mov rbx, rdi
    rbx = v4434;

    // 0x14056c0bd: xor rbx, r10
    rbx = t19;

    // 0x14056c0c0: imul rbx, r10
    rbx = t20;

    // 0x14056c0c4: mov rcx, rbx
    rcx = v4766;

    // 0x14056c0c7: shr rcx, 0x3c
    rcx = t21;

    // 0x14056c0cb: mov r14, rbx
    r14 = v4766;

    // 0x14056c0ce: shr r14, 0x20
    r14 = t22;

    // 0x14056c0d2: shr r14, cl
    r14 = t23;

    // 0x14056c0d5: xor r14, rbx
    r14 = t24;

    // 0x14056c0d8: imul r14, r10
    r14 = t25;

    // 0x14056c0dc: xor r14, rsi
    r14 = t26;

    // 0x14056c0e9: xor rcx, r14
    rcx = t27;

    // 0x14056c0ec: mov r8, qword ptr [rbp - 0x38]
    r8 = v2822;

    // 0x14056c0f3: mov rdx, qword ptr [rbp - 8]
    rdx = v3235;

    // 0x14056c112: or rcx, r11
    rcx = t28;

    // 0x14056c115: sete bl
    rbx = t29;

    // 0x14056c122: mov r11, rdi
    r11 = v4434;

    // 0x14056c125: xor r11, r10
    r11 = t30;

    // 0x14056c128: imul r11, r10
    r11 = t31;

    // 0x14056c12c: mov rcx, r11
    rcx = v4880;

    // 0x14056c12f: shr rcx, 0x3c
    rcx = t32;

    // 0x14056c133: mov r14, r11
    r14 = v4880;

    // 0x14056c136: shr r14, 0x20
    r14 = t33;

    // 0x14056c13a: shr r14, cl
    r14 = t34;

    // 0x14056c13d: xor r14, r11
    r14 = t35;

    // 0x14056c140: imul r14, r10
    r14 = t36;

    // 0x14056c146: xor r14, rsi
    r14 = t37;

    // 0x14056c15c: sete r10b
    r10 = t38;

    // 0x14056c166: mov rdx, r10
    rdx = v4950;

    // 0x14056c17a: xor rdi, r10
    rdi = t39;

    // 0x14056c17d: imul rdi, r10
    rdi = t40;

    // 0x14056c181: mov rcx, rdi
    rcx = v4979;

    // 0x14056c184: shr rcx, 0x3c
    rcx = t41;

    // 0x14056c188: mov r11, rdi
    r11 = v4979;

    // 0x14056c18b: shr r11, 0x20
    r11 = t42;

    // 0x14056c18f: shr r11, cl
    r11 = t43;

    // 0x14056c192: xor r11, rdi
    r11 = t44;

    // 0x14056c195: imul r11, r10
    r11 = t45;

    // 0x14056c199: xor r11, rsi
    r11 = t46;

    // 0x14056c19c: lea rcx, [r9 + r15]
    rcx = v4629;

    // 0x14056c1a4: sub r11, rcx
    r11 = t47;

    // 0x14056c1b1: add rcx, r11
    rcx = t48;

    // 0x14056c1b8: mov rsi, rcx
    rsi = v5057;

    // 0x14056c1bf: mov r12, qword ptr [rbp - 0x18]
    r12 = v3338;

    // 0x14056c1c9: add r15, rsi
    r15 = v5061;

    // 0x14056c1cc: lea rsi, [r15 + r9]
    rsi = v4629;

    // 0x14056c1ef: add rsi, rdi
    rsi = v5093;

    // 0x14056c1ff: mov r8, rcx
    r8 = v5143;

    // 0x14056c20c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3944;

    // 0x14056c210: mov rsi, r14
    rsi = v5155;

    // 0x14056c213: xor rsi, r10
    rsi = t49;

    // 0x14056c216: imul rsi, r10
    rsi = t50;

    // 0x14056c21a: mov rcx, rsi
    rcx = v5166;

    // 0x14056c21d: shr rcx, 0x3c
    rcx = t51;

    // 0x14056c221: mov rdi, rsi
    rdi = v5166;

    // 0x14056c224: shr rdi, 0x20
    rdi = t52;

    // 0x14056c228: shr rdi, cl
    rdi = t53;

    // 0x14056c22b: xor rdi, rsi
    rdi = t54;

    // 0x14056c238: mov rbx, r14
    rbx = v5155;

    // 0x14056c23b: xor rbx, r11
    rbx = t55;

    // 0x14056c23e: imul rbx, r11
    rbx = t56;

    // 0x14056c242: mov rcx, rbx
    rcx = v5213;

    // 0x14056c245: shr rcx, 0x3c
    rcx = t57;

    // 0x14056c249: mov rsi, rbx
    rsi = v5213;

    // 0x14056c24c: shr rsi, 0x20
    rsi = t58;

    // 0x14056c250: shr rsi, cl
    rsi = t59;

    // 0x14056c253: imul rdi, r10
    rdi = t60;

    // 0x14056c257: xor rsi, rbx
    rsi = t61;

    // 0x14056c25a: imul rsi, r11
    rsi = t62;

    // 0x14056c25e: xor rdi, rsi
    rdi = t63;

    // 0x14056c26b: mov r11, r14
    r11 = v5155;

    // 0x14056c26e: xor r11, r10
    r11 = t64;

    // 0x14056c271: imul r11, r10
    r11 = t65;

    // 0x14056c275: mov rcx, r11
    rcx = v5275;

    // 0x14056c278: shr rcx, 0x3c
    rcx = t66;

    // 0x14056c27c: mov rbx, r11
    rbx = v5275;

    // 0x14056c27f: shr rbx, 0x20
    rbx = t67;

    // 0x14056c283: shr rbx, cl
    rbx = t68;

    // 0x14056c290: xor rcx, rdi
    rcx = t69;

    // 0x14056c293: xor rbx, r11
    rbx = t70;

    // 0x14056c296: imul rbx, r10
    rbx = t71;

    // 0x14056c29a: xor rbx, rsi
    rbx = t72;

    // 0x14056c2a7: xor rdi, rbx
    rdi = t73;

    // 0x14056c2aa: or rdi, rcx
    rdi = t74;

    // 0x14056c2b7: mov r11, r14
    r11 = v5155;

    // 0x14056c2ba: xor r11, r10
    r11 = t75;

    // 0x14056c2bd: imul r11, r10
    r11 = t76;

    // 0x14056c2c1: mov rcx, r11
    rcx = v5358;

    // 0x14056c2c4: shr rcx, 0x3c
    rcx = t77;

    // 0x14056c2c8: mov rbx, r11
    rbx = v5358;

    // 0x14056c2cb: shr rbx, 0x20
    rbx = t78;

    // 0x14056c2cf: shr rbx, cl
    rbx = t79;

    // 0x14056c2d2: xor rbx, r11
    rbx = t80;

    // 0x14056c2d5: imul rbx, r10
    rbx = t81;

    // 0x14056c2d9: xor rbx, rsi
    rbx = t82;

    // 0x14056c2e6: xor rcx, rbx
    rcx = t83;

    // 0x14056c305: or rcx, rdi
    rcx = t84;

    // 0x14056c30f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4167;

    // 0x14056c31b: sete r8b
    r8 = t85;

    // 0x14056c329: mov rdx, rax
    rdx = v4159;

    // 0x14056c32c: and rdx, rcx
    rdx = t86;

    // 0x14056c32f: lea rsi, [rax + rdi]
    rsi = v4159;

    // 0x14056c333: and rsi, rcx
    rsi = t87;

    // 0x14056c336: mov rcx, rdi
    rcx = v5471;

    // 0x14056c33d: shr rax, 0x24
    rax = t88;

    // 0x14056c344: adc eax, ecx
    rax = t89;

    // 0x14056c346: shl rax, 0x24
    rax = t90;

    // 0x14056c34a: or rax, rsi
    rax = t91;

    // 0x14056c357: mov rdi, rax
    rdi = v5546;

    // 0x14056c35a: xor rdi, rdx
    rdi = t92;

    // 0x14056c35d: imul rdi, rdx
    rdi = t93;

    // 0x14056c361: mov rcx, rdi
    rcx = v5564;

    // 0x14056c364: shr rcx, 0x3c
    rcx = t94;

    // 0x14056c368: mov rsi, rdi
    rsi = v5564;

    // 0x14056c36b: shr rsi, 0x20
    rsi = t95;

    // 0x14056c36f: shr rsi, cl
    rsi = t96;

    // 0x14056c372: xor rsi, rdi
    rsi = t97;

    // 0x14056c37f: mov r10, rax
    r10 = v5546;

    // 0x14056c382: xor r10, rdi
    r10 = t98;

    // 0x14056c385: imul r10, rdi
    r10 = t99;

    // 0x14056c389: mov rcx, r10
    rcx = v5611;

    // 0x14056c38c: shr rcx, 0x3c
    rcx = t100;

    // 0x14056c390: mov r11, r10
    r11 = v5611;

    // 0x14056c393: shr r11, 0x20
    r11 = t101;

    // 0x14056c397: shr r11, cl
    r11 = t102;

    // 0x14056c39a: imul rsi, rdx
    rsi = t103;

    // 0x14056c39e: xor r11, r10
    r11 = t104;

    // 0x14056c3a1: imul r11, rdi
    r11 = t105;

    // 0x14056c3a5: xor r11, rsi
    r11 = t106;

    // 0x14056c3b7: sete dl
    rdx = t107;

    // 0x14056c3c4: mov r10, rax
    r10 = v5546;

    // 0x14056c3c7: xor r10, rdi
    r10 = t108;

    // 0x14056c3ca: imul r10, rdi
    r10 = t109;

    // 0x14056c3ce: mov rcx, r10
    rcx = v5692;

    // 0x14056c3d1: shr rcx, 0x3c
    rcx = t110;

    // 0x14056c3d5: mov r11, r10
    r11 = v5692;

    // 0x14056c3d8: shr r11, 0x20
    r11 = t111;

    // 0x14056c3dc: shr r11, cl
    r11 = t112;

    // 0x14056c3df: and edx, r14d
    rdx = t113;

    // 0x14056c3e2: xor r11, r10
    r11 = t114;

    // 0x14056c3e5: imul r11, rdi
    r11 = t115;

    // 0x14056c3e9: xor r11, rsi
    r11 = t116;

    // 0x14056c3fb: sete dil
    rdi = t117;

    // 0x14056c409: mov r11, rax
    r11 = v5546;

    // 0x14056c40c: xor r11, r10
    r11 = t118;

    // 0x14056c40f: imul r11, r10
    r11 = t119;

    // 0x14056c413: mov rcx, r11
    rcx = v5777;

    // 0x14056c416: shr rcx, 0x3c
    rcx = t120;

    // 0x14056c41a: mov r14, r11
    r14 = v5777;

    // 0x14056c41d: shr r14, 0x20
    r14 = t121;

    // 0x14056c421: shr r14, cl
    r14 = t122;

    // 0x14056c424: xor r14, r11
    r14 = t123;

    // 0x14056c427: imul r14, r10
    r14 = t124;

    // 0x14056c42b: xor r14, rsi
    r14 = t125;

    // 0x14056c43d: sete bl
    rbx = t126;

    // 0x14056c440: and ebx, edi
    rbx = t127;

    // 0x14056c442: and ebx, edx
    rbx = t128;

    // 0x14056c44e: xor rax, rdi
    rax = t129;

    // 0x14056c451: imul rax, rdi
    rax = t130;

    // 0x14056c455: mov rcx, rax
    rcx = v5868;

    // 0x14056c458: shr rcx, 0x3c
    rcx = t131;

    // 0x14056c45c: mov rdx, rax
    rdx = v5868;

    // 0x14056c45f: shr rdx, 0x20
    rdx = t132;

    // 0x14056c463: shr rdx, cl
    rdx = t133;

    // 0x14056c466: or r8d, ebx
    r8 = t134;

    // 0x14056c470: xor rdx, rax
    rdx = t135;

    // 0x14056c473: imul rdx, rdi
    rdx = t136;

    // 0x14056c477: xor rdx, rsi
    rdx = t137;

    // 0x14056c47a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5057;

    // 0x14056c47e: add rcx, qword ptr [rbp - 0x50]
    rcx = v5026;

    // 0x14056c48c: mov rax, qword ptr [rbp - 0x68]
    rax = v4369;

    // 0x14056c499: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4527;

    // 0x14056c4b6: sub rax, rdi
    rax = v5953;

    // 0x14056c4c6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5105;

    // 0x14056c4d5: sub rax, rdi
    rax = v6017;

    // 0x14056c4f1: sub rax, rdi
    rax = v6052;

    // 0x14056c501: add rdi, rdx
    rdi = t138;

    // 0x14056c50b: sub rdx, rcx
    rdx = t139;

    // 0x14056c50e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5118;

    // 0x14056c512: sub rdx, rcx
    rdx = v6122;

    // 0x14056c515: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5438;

    // 0x14056c519: sub rdx, rdi
    rdx = v6132;

    // 0x14056c526: add rax, rdx
    rax = t140;

    // 0x14056c529: add r9, r15
    r9 = v5971;

    // 0x14056c52c: add r9, rcx
    r9 = v6160;

    // 0x14056c52f: add r9, rdi
    r9 = v6168;

    // 0x14056c543: add rcx, rax
    rcx = v6186;

    // 0x14056c554: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2822;

    // 0x14056c586: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3075;

    // 0x14056c58a: or rdx, qword ptr [rbp - 0xa0]
    rdx = v3179;

    // 0x14056c591: or rdx, rsi
    rdx = v5979;

    // 0x14056c594: or rdx, qword ptr [rbp - 0xa8]
    rdx = v2988;

    // 0x14056c59b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2820;

    // 0x14056c5b8: sub r13, r15
    r13 = v6312;

    // 0x14056c5bb: add r15, rcx
    r15 = v6260;

    // 0x14056c5be: and rcx, qword ptr [rbp - 0x78]
    rcx = t141;

    // 0x14056c5c2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3944;

    // 0x14056c5c6: sub r11, rcx
    r11 = t142;

    // 0x14056c5cd: add rcx, rdx
    rcx = v6336;

    // 0x14056c5da: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3196;

    // 0x14056c5e1: imul r14, rdi
    r14 = v6365;

    // 0x14056c5e5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3826;

    // 0x14056c5ec: sub rsi, rcx
    rsi = t143;

    // 0x14056c5ef: add rax, rsi
    rax = t144;

    // 0x14056c5f2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4828;

    // 0x14056c5fd: add rdx, rax
    rdx = v6401;

    // 0x14056c600: sub r11, rdx
    r11 = v6345;

    // 0x14056c603: mov r10, qword ptr [rbp - 0x10]
    r10 = v5471;

    // 0x14056c607: sub r10, rcx
    r10 = t145;

    // 0x14056c60a: add rcx, rax
    rcx = v6357;

    // 0x14056c60d: sub r10, rax
    r10 = v6423;

    // 0x14056c610: mov rsi, rbx
    rsi = v6035;

    // 0x14056c613: mov rdx, rbx
    rdx = v6035;

    // 0x14056c616: mov r8, qword ptr [rbp - 8]
    r8 = v5425;

    // 0x14056c61a: or rdx, r8
    rdx = v6451;

    // 0x14056c61d: or rdx, r12
    rdx = v6399;

    // 0x14056c620: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4950;

    // 0x14056c627: or rdx, r9
    rdx = v6467;

    // 0x14056c634: imul rax, rdi
    rax = v6476;

    // 0x14056c645: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4527;

    // 0x14056c651: sub rax, rbx
    rax = v6478;

    // 0x14056c669: sub rax, rbx
    rax = v6509;

    // 0x14056c681: mov rbx, r9
    rbx = v6467;

    // 0x14056c684: or rbx, rsi
    rbx = v6447;

    // 0x14056c687: mov rsi, r11
    rsi = v6413;

    // 0x14056c68e: add rcx, rsi
    rcx = v6431;

    // 0x14056c691: sub r10, rsi
    r10 = v6439;

    // 0x14056c694: sub r11, rsi
    r11 = v6413;

    // 0x14056c69b: add rcx, r10
    rcx = v6590;

    // 0x14056c69e: mov rsi, r11
    rsi = v6606;

    // 0x14056c6a1: sub rsi, r10
    rsi = v6626;

    // 0x14056c6a4: mov r9, qword ptr [rbp - 0x28]
    r9 = v5905;

    // 0x14056c6ac: add rsi, rcx
    rsi = v6618;

    // 0x14056c6af: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x14056c6b6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6198;

    // 0x14056c6c1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3075;

    // 0x14056c6c5: or r8, rdi
    r8 = v6492;

    // 0x14056c6c8: or r8, qword ptr [rbp - 0xa0]
    r8 = v3179;

    // 0x14056c6d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2822;

    // 0x14056c6e6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4395;

    // 0x14056c6ea: shr rsi, cl
    rsi = t146;

    // 0x14056c6ed: or r8, rdx
    r8 = v6469;

    // 0x14056c6f0: or r8, qword ptr [rbp - 0xa8]
    r8 = v2988;

    // 0x14056c6f7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4382;

    // 0x14056c6fe: sub rdi, rsi
    rdi = t147;

    // 0x14056c701: or r8, r9
    r8 = v6636;

    // 0x14056c70c: add rdi, rsi
    rdi = v6720;

    // 0x14056c713: mov rcx, r13
    rcx = v6320;

    // 0x14056c71a: mov r8, qword ptr [rbp - 0x120]
    r8 = v3806;

    // 0x14056c72c: sub r13, r8
    r13 = v6816;

    // 0x14056c733: mov r9, qword ptr [rbp - 0x80]
    r9 = v2820;

    // 0x14056c737: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4449;

    // 0x14056c749: add r9, rdi
    r9 = v6838;

    // 0x14056c76e: sub rdi, r8
    rdi = v6872;

    // 0x14056c771: sub r12, r8
    r12 = v6880;

    // 0x14056c774: add r15, r8
    r15 = v6328;

    // 0x14056c777: sub rdi, r13
    rdi = v6888;

    // 0x14056c77a: sub r12, r13
    r12 = v6896;

    // 0x14056c77d: add r15, r13
    r15 = v6904;

    // 0x14056c780: mov rbx, qword ptr [rbp - 8]
    rbx = v5425;

    // 0x14056c788: sub r12, rdi
    r12 = v6920;

    // 0x14056c78b: add r15, rdi
    r15 = v6928;

    // 0x14056c78e: mov r9, qword ptr [rbp - 0x28]
    r9 = v5905;

    // 0x14056c796: add r15, r12
    r15 = v6950;

    // 0x14056c7a0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4395;

    // 0x14056c7a4: sub rcx, rsi
    rcx = t148;

    // 0x14056c7a7: mov r13, qword ptr [rbp - 0x40]
    r13 = v6751;

    // 0x14056c7af: add rcx, rsi
    rcx = v6720;

    // 0x14056c7b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4209;

    // 0x14056c7c7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4296;

    // 0x14056c7d1: or rsi, rdx
    rsi = v7029;

    // 0x14056c7d4: or rsi, r9
    rsi = v7036;

    // 0x14056c7e1: imul rcx, rsi
    rcx = v7050;

    // 0x14056c7f2: imul rsi, qword ptr [rbp - 0xf0]
    rsi = v4408;

    // 0x14056c80f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4421;

    // 0x14056c816: imul rsi, r8
    rsi = t149;

    // 0x14056c81a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3196;

    // 0x14056c821: imul rdi, r8
    rdi = v7085;

    // 0x14056c82f: mov r12, rdi
    r12 = v7093;

    // 0x14056c832: imul r12, r15
    r12 = t150;

    // 0x14056c836: add r12, rsi
    r12 = t151;

    // 0x14056c839: imul rdi, rcx
    rdi = t152;

    // 0x14056c847: imul rcx, r8
    rcx = t153;

    // 0x14056c84b: add rcx, rdi
    rcx = t154;

    // 0x14056c853: imul r8, r15
    r8 = t155;

    // 0x14056c857: add r8, rdi
    r8 = t156;

    // 0x14056c85a: add r12, rcx
    r12 = v7105;

    // 0x14056c85d: sub r8, rcx
    r8 = v7139;

    // 0x14056c860: or rdx, r9
    rdx = v6958;

    // 0x14056c867: add rdx, r12
    rdx = v7147;

    // 0x14056c871: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4436;

    // 0x14056c878: sub rdx, r10
    rdx = t157;

    // 0x14056c885: add rcx, rdx
    rcx = t158;

    // 0x14056c899: add rdx, rcx
    rdx = v7219;

    // 0x14056c8a3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6037;

    // 0x14056c8a7: add rcx, qword ptr [rbp - 0x48]
    rcx = v5981;

    // 0x14056c8ab: add rcx, qword ptr [rbp - 0xc0]
    rcx = v6070;

    // 0x14056c8b2: mov rdx, rcx
    rdx = v7256;

    // 0x14056c8bf: add rcx, rdx
    rcx = v7266;

    // 0x14056c8c2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6103;

    // 0x14056c8cd: add rcx, rdx
    rcx = v7268;

    // 0x14056c8d7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5998;

    // 0x14056c8e2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6560;

    // 0x14056c8e6: sub rax, rdi
    rax = v6542;

    // 0x14056c8fe: sub rax, rcx
    rax = v7316;

    // 0x14056c912: sub rax, rdx
    rax = v7338;

    // 0x14056c926: add r14, qword ptr [rbp - 0x30]
    r14 = v6375;

    // 0x14056c92a: add r14, qword ptr [rbp - 0x70]
    r14 = v7382;

    // 0x14056c92e: add r14, rdi
    r14 = v7390;

    // 0x14056c931: add r14, rcx
    r14 = v7398;

    // 0x14056c934: add r14, rdx
    r14 = v7406;

    // 0x14056c937: add r14, rsi
    r14 = v7414;

    // 0x14056c94b: mov r12, r11
    r12 = v6650;

    // 0x14056c955: pop rbp
    rbp = v2057;

    // 0x14041a271: mov rsp, r12
    rsp = v7448;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6642;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6773;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6964;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6999;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7066;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7174;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7227;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004e1c5: mov rsi, r8
    rsi = v7482;

    // 0x14004e1c8: mov rbx, rdx
    rbx = v7532;

    // 0x14004e1cb: mov rax, rcx
    rax = v7476;

    // 0x14004e1ec: mov r9, rbx
    r9 = v7636;

    // 0x14004e1f3: mov r15, r9
    r15 = v7648;

    // 0x14004e1fa: mov rcx, r9
    rcx = v7648;

    // 0x14004e218: shl rsi, 0x28
    rsi = t159;

    // 0x14004e21c: or rsi, rax
    rsi = t160;

    // 0x14004e27e: lea rdx, [rsi + 0x20]
    rdx = t161;

    // 0x14004e2b8: mov rcx, rbx
    rcx = v7756;

    // 0x14004d6e9: mov r8, rcx
    r8 = v7779;

    // 0x14004d6f6: mov r9, rcx
    r9 = v7779;

    // 0x14004d6fd: mov r10, r9
    r10 = v7903;

    // 0x14004d704: mov rcx, r9
    rcx = v7903;

    // 0x14004d722: mov r13, rdx
    r13 = v7739;

    // 0x14004d80f: mov rsi, qword ptr [rsp + 0x30]
    rsi = v7897;

    // 0x14004d814: mov r12, qword ptr [rsp + 0x28]
    r12 = v7954;

    // 0x14004d8a9: mov r14, qword ptr [r13 + 8]
    r14 = 0x0;

    // 0x14004d903: mov r9, rcx
    r9 = v8030;

    // 0x14004d90d: imul r15, r12
    r15 = 0x11c0a9df62708015;

    // 0x14004d91b: mov r8, rsi
    r8 = v8065;

    // 0x14014ff78: mov rsi, r8
    rsi = v8102;

    // 0x14014ff7b: mov rax, rcx
    rax = v8081;

    // 0x14014ff88: mov r10, rsi
    r10 = v8172;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8180;

    // 0x14014ff96: mov rcx, r10
    rcx = v8180;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8048;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8074;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8236;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8299;

    // 0x140097d94: mov rax, rcx
    rax = v8276;

    // 0x140097da1: mov r10, rcx
    r10 = v8276;

    // 0x140097da8: mov rsi, r10
    rsi = v8357;

    // 0x140097daf: mov rcx, r10
    rcx = v8357;

    // 0x140097db6: shr rsi, cl
    rsi = v8363;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8412;

    // 0x140097e1c: mov rax, r10
    rax = v8449;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049b886: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e7370: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e737e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400e7390: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400e73a5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x14056ba59: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14056bb14: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2988;

    // 0x14056bb5d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3075;

    // 0x14056bba5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bbac: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3179;

    // 0x14056bbbd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3196;

    // 0x14056bbd4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd3035edeb778bba0;

    // 0x14056bbdb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3235;

    // 0x14056bc0d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3291;

    // 0x14056bc1d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc26aeba8fc20e6b2;

    // 0x14056bc20: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x68;
    *(uint8_t*)0x7fff001fedfe = 0x7e;
    *(uint8_t*)0x7fff001fedfd = 0xcf;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0x16;
    *(uint8_t*)0x7fff001fedfa = 0xb2;
    *(uint8_t*)0x7fff001fedf9 = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x14056bc2b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3338;

    // 0x14056bc3f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x14056bcdb: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bce1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14056bceb: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd19: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd2a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd37: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd43: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd72: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xfe;
    *(uint8_t*)0x7fff001fed16 = 0x35;
    *(uint8_t*)0x7fff001fed15 = 0x73;
    *(uint8_t*)0x7fff001fed14 = 0x3f;
    *(uint8_t*)0x7fff001fed13 = 0x51;
    *(uint8_t*)0x7fff001fed12 = 0xdf;
    *(uint8_t*)0x7fff001fed11 = 0x71;
    *(uint64_t*)0x7fff001fed10 = v3806;

    // 0x14056bd88: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3826;

    // 0x14056bddd: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x3326eac;

    // 0x14056bde6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3924;

    // 0x14056bdf2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t246;
    *(uint8_t*)0x7fff001fee06 = t247;
    *(uint8_t*)0x7fff001fee05 = t248;
    *(uint8_t*)0x7fff001fee04 = t249;
    *(uint8_t*)0x7fff001fee03 = t250;
    *(uint8_t*)0x7fff001fee02 = t251;
    *(uint8_t*)0x7fff001fee01 = t252;
    *(uint64_t*)0x7fff001fee00 = v3944;

    // 0x14056beba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4167;

    // 0x14056bedb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4209;

    // 0x14056bf25: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4296;

    // 0x14056bf63: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x14056bf6c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t253;
    *(uint8_t*)0x7fff001fed5e = t254;
    *(uint8_t*)0x7fff001fed5d = t255;
    *(uint8_t*)0x7fff001fed5c = t256;
    *(uint8_t*)0x7fff001fed5b = t257;
    *(uint8_t*)0x7fff001fed5a = t258;
    *(uint8_t*)0x7fff001fed59 = t259;
    *(uint64_t*)0x7fff001fed58 = v4382;

    // 0x14056bf7b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t260;
    *(uint8_t*)0x7fff001fedbe = t261;
    *(uint8_t*)0x7fff001fedbd = t262;
    *(uint8_t*)0x7fff001fedbc = t263;
    *(uint8_t*)0x7fff001fedbb = t264;
    *(uint8_t*)0x7fff001fedba = t265;
    *(uint8_t*)0x7fff001fedb9 = t266;
    *(uint64_t*)0x7fff001fedb8 = v4395;

    // 0x14056bf87: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t267;
    *(uint8_t*)0x7fff001fed46 = t268;
    *(uint8_t*)0x7fff001fed45 = t269;
    *(uint8_t*)0x7fff001fed44 = t270;
    *(uint8_t*)0x7fff001fed43 = t271;
    *(uint8_t*)0x7fff001fed42 = t272;
    *(uint8_t*)0x7fff001fed41 = t273;
    *(uint64_t*)0x7fff001fed40 = v4408;

    // 0x14056bf96: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t274;
    *(uint8_t*)0x7fff001fed3e = t275;
    *(uint8_t*)0x7fff001fed3d = t276;
    *(uint8_t*)0x7fff001fed3c = t277;
    *(uint8_t*)0x7fff001fed3b = t278;
    *(uint8_t*)0x7fff001fed3a = t279;
    *(uint8_t*)0x7fff001fed39 = t280;
    *(uint64_t*)0x7fff001fed38 = v4421;

    // 0x14056bfad: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t281;
    *(uint8_t*)0x7fff001fed2e = t282;
    *(uint8_t*)0x7fff001fed2d = t283;
    *(uint8_t*)0x7fff001fed2c = t284;
    *(uint8_t*)0x7fff001fed2b = t285;
    *(uint8_t*)0x7fff001fed2a = t286;
    *(uint8_t*)0x7fff001fed29 = t287;
    *(uint64_t*)0x7fff001fed28 = v4436;

    // 0x14056bfbb: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x9b;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0xaa;
    *(uint8_t*)0x7fff001fed54 = 0xcd;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0xc6;
    *(uint8_t*)0x7fff001fed51 = 0xba;
    *(uint64_t*)0x7fff001fed50 = v4449;

    // 0x14056bfc6: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xe1;
    *(uint64_t*)0x7fff001ff008 = v3881;

    // 0x14056bfe0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3df17a8b39ec0566;

    // 0x14056bfe7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4510;

    // 0x14056bffb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4527;

    // 0x14056c0fa: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x14056c153: cmp r14, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x14056c169: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4950;

    // 0x14056c1a0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5026;

    // 0x14056c1bb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5057;

    // 0x14056c1e0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5105;

    // 0x14056c1eb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5118;

    // 0x14056c2f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5425;

    // 0x14056c2fe: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5438;

    // 0x14056c317: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5471;

    // 0x14056c341: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056c344: adc eax, ecx
    *(bytes<0>*)<sym> = t289;

    // 0x14056c3b4: cmp r11, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x14056c3df: and edx, r14d
    *(bytes<0>*)<sym> = t291;

    // 0x14056c3f8: cmp r11, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x14056c43a: cmp r14, rcx
    *(bytes<0>*)<sym> = t293;

    // 0x14056c440: and ebx, edi
    *(bytes<0>*)<sym> = t294;

    // 0x14056c442: and ebx, edx
    *(bytes<0>*)<sym> = t295;

    // 0x14056c466: or r8d, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x14056c46c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5905;

    // 0x14056c4a1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5981;

    // 0x14056c4b2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0xb9;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0x79;
    *(uint8_t*)0x7fff001fede2 = 0x7d;
    *(uint8_t*)0x7fff001fede1 = 0x8b;
    *(uint64_t*)0x7fff001fede0 = v5998;

    // 0x14056c4d1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6037;

    // 0x14056c4ea: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6070;

    // 0x14056c504: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t297;
    *(uint8_t*)0x7fff001fed7e = t298;
    *(uint8_t*)0x7fff001fed7d = t299;
    *(uint8_t*)0x7fff001fed7c = t300;
    *(uint8_t*)0x7fff001fed7b = t301;
    *(uint8_t*)0x7fff001fed7a = t302;
    *(uint8_t*)0x7fff001fed79 = t303;
    *(uint64_t*)0x7fff001fed78 = v6103;

    // 0x14056c546: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc5;
    *(uint8_t*)0x7fff001fee1e = 0x50;
    *(uint8_t*)0x7fff001fee1d = 0xd9;
    *(uint8_t*)0x7fff001fee1c = 0x53;
    *(uint8_t*)0x7fff001fee1b = 0x8f;
    *(uint8_t*)0x7fff001fee1a = 0x74;
    *(uint8_t*)0x7fff001fee19 = 0xb7;
    *(uint64_t*)0x7fff001fee18 = v6198;

    // 0x14056c575: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xf5;
    *(uint8_t*)0x7fff001fedde = 0xbf;
    *(uint8_t*)0x7fff001feddd = 0x85;
    *(uint8_t*)0x7fff001feddc = 0x51;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0x1c;
    *(uint8_t*)0x7fff001fedd9 = 0xd1;
    *(uint64_t*)0x7fff001fedd8 = v6240;

    // 0x14056c5a2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xa;
    *(uint8_t*)0x7fff001fedd6 = 0x40;
    *(uint8_t*)0x7fff001fedd5 = 0x7a;
    *(uint8_t*)0x7fff001fedd4 = 0xae;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0xe3;
    *(uint8_t*)0x7fff001fedd1 = 0x2e;
    *(uint64_t*)0x7fff001fedd0 = v6293;

    // 0x14056c64d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6494;

    // 0x14056c665: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6527;

    // 0x14056c67d: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6560;

    // 0x14056c6ba: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc5;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0xd9;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0xb7;
    *(uint64_t*)0x7fff001fee40 = v6652;

    // 0x14056c6bd: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v6642;

    // 0x14056c704: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6751;

    // 0x14056c70f: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v6773;

    // 0x14056c799: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v6964;

    // 0x14056c7b2: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
    *(uint64_t*)0x7fff001fef40 = v6999;

    // 0x14056c7fa: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v7066;

    // 0x14056c86a: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v7174;

    // 0x14056c89c: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0xb0;
    *(uint8_t*)0x7fff001fefb6 = 0xd;
    *(uint8_t*)0x7fff001fefb5 = 0x53;
    *(uint8_t*)0x7fff001fefb4 = 0xbf;
    *(uint8_t*)0x7fff001fefb3 = 0xcb;
    *(uint8_t*)0x7fff001fefb2 = 0xa8;
    *(uint8_t*)0x7fff001fefb1 = 0xd4;
    *(uint64_t*)0x7fff001fefb0 = v7227;

    // 0x14056c8d0: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7282;

    // 0x14056c8db: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7301;

    // 0x14041a274: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14041a279;

    // 0x14041a281: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14041a285;

    // 0x14004e1b8: push r15
    *(uint8_t*)0x7fff001feff7 = t339;
    *(uint8_t*)0x7fff001feff6 = t340;
    *(uint8_t*)0x7fff001feff5 = t341;
    *(uint8_t*)0x7fff001feff4 = t342;
    *(uint8_t*)0x7fff001feff3 = t343;
    *(uint8_t*)0x7fff001feff2 = t344;
    *(uint8_t*)0x7fff001feff1 = t345;
    *(uint64_t*)0x7fff001feff0 = v7512;

    // 0x14004e1ba: push r14
    *(uint8_t*)0x7fff001fefef = t346;
    *(uint8_t*)0x7fff001fefee = t347;
    *(uint8_t*)0x7fff001fefed = t348;
    *(uint8_t*)0x7fff001fefec = t349;
    *(uint8_t*)0x7fff001fefeb = t350;
    *(uint8_t*)0x7fff001fefea = t351;
    *(uint8_t*)0x7fff001fefe9 = t352;
    *(uint64_t*)0x7fff001fefe8 = v7488;

    // 0x14004e1bc: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7486;

    // 0x14004e1be: push rsi
    *(uint8_t*)0x7fff001fefdf = t353;
    *(uint8_t*)0x7fff001fefde = t354;
    *(uint8_t*)0x7fff001fefdd = t355;
    *(uint8_t*)0x7fff001fefdc = t356;
    *(uint8_t*)0x7fff001fefdb = t357;
    *(uint8_t*)0x7fff001fefda = t358;
    *(uint8_t*)0x7fff001fefd9 = t359;
    *(uint64_t*)0x7fff001fefd8 = v7496;

    // 0x14004e1bf: push rdi
    *(uint8_t*)0x7fff001fefd7 = t360;
    *(uint8_t*)0x7fff001fefd6 = t361;
    *(uint8_t*)0x7fff001fefd5 = t362;
    *(uint8_t*)0x7fff001fefd4 = t363;
    *(uint8_t*)0x7fff001fefd3 = t364;
    *(uint8_t*)0x7fff001fefd2 = t365;
    *(uint8_t*)0x7fff001fefd1 = t366;
    *(uint64_t*)0x7fff001fefd0 = v7528;

    // 0x14004e1c0: push rbx
    *(uint8_t*)0x7fff001fefcf = t367;
    *(uint8_t*)0x7fff001fefce = t368;
    *(uint8_t*)0x7fff001fefcd = t369;
    *(uint8_t*)0x7fff001fefcc = t370;
    *(uint8_t*)0x7fff001fefcb = t371;
    *(uint8_t*)0x7fff001fefca = t372;
    *(uint8_t*)0x7fff001fefc9 = t373;
    *(uint64_t*)0x7fff001fefc8 = v7526;

    // 0x14004e223: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004e2bb: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x4;
    *(uint8_t*)0x7fff001fef99 = 0xe2;
    *(uint64_t*)0x7fff001fef98 = 0x14004e2be;

    // 0x14004d6d9: push r15
    *(uint8_t*)0x7fff001fef97 = 0xf4;
    *(uint8_t*)0x7fff001fef96 = 0xbf;
    *(uint8_t*)0x7fff001fef95 = 0xd8;
    *(uint8_t*)0x7fff001fef94 = 0x12;
    *(uint8_t*)0x7fff001fef93 = 0x4a;
    *(uint8_t*)0x7fff001fef92 = 0x99;
    *(uint8_t*)0x7fff001fef91 = 0xb6;
    *(uint64_t*)0x7fff001fef90 = v7690;

    // 0x14004d6db: push r14
    *(uint8_t*)0x7fff001fef8f = t346;
    *(uint8_t*)0x7fff001fef8e = t347;
    *(uint8_t*)0x7fff001fef8d = t348;
    *(uint8_t*)0x7fff001fef8c = t349;
    *(uint8_t*)0x7fff001fef8b = t350;
    *(uint8_t*)0x7fff001fef8a = t351;
    *(uint8_t*)0x7fff001fef89 = t352;
    *(uint64_t*)0x7fff001fef88 = v7488;

    // 0x14004d6dd: push r13
    *(uint8_t*)0x7fff001fef87 = t374;
    *(uint8_t*)0x7fff001fef86 = t375;
    *(uint8_t*)0x7fff001fef85 = t376;
    *(uint8_t*)0x7fff001fef84 = t377;
    *(uint8_t*)0x7fff001fef83 = t378;
    *(uint8_t*)0x7fff001fef82 = t379;
    *(uint8_t*)0x7fff001fef81 = t380;
    *(uint64_t*)0x7fff001fef80 = v7510;

    // 0x14004d6df: push r12
    *(uint8_t*)0x7fff001fef7f = 0x38;
    *(uint8_t*)0x7fff001fef7e = 0xe1;
    *(uint8_t*)0x7fff001fef7d = 0xd;
    *(uint8_t*)0x7fff001fef7c = 0x12;
    *(uint8_t*)0x7fff001fef7b = 0x77;
    *(uint8_t*)0x7fff001fef7a = 0xd2;
    *(uint8_t*)0x7fff001fef79 = 0xd1;
    *(uint64_t*)0x7fff001fef78 = v7677;

    // 0x14004d6e1: push rsi
    *(uint8_t*)0x7fff001fef77 = t381;
    *(uint8_t*)0x7fff001fef76 = t382;
    *(uint8_t*)0x7fff001fef75 = t383;
    *(uint8_t*)0x7fff001fef74 = t384;
    *(uint8_t*)0x7fff001fef73 = t385;
    *(uint8_t*)0x7fff001fef72 = t386;
    *(uint8_t*)0x7fff001fef71 = t387;
    *(uint64_t*)0x7fff001fef70 = v7704;

    // 0x14004d6e2: push rdi
    *(uint8_t*)0x7fff001fef6f = 0x6a;
    *(uint8_t*)0x7fff001fef6e = 0x64;
    *(uint8_t*)0x7fff001fef6d = 0x12;
    *(uint8_t*)0x7fff001fef6c = 0x73;
    *(uint8_t*)0x7fff001fef6b = 0xef;
    *(uint8_t*)0x7fff001fef6a = 0xee;
    *(uint8_t*)0x7fff001fef69 = 0xf4;
    *(uint64_t*)0x7fff001fef68 = v7732;

    // 0x14004d6e3: push rbp
    *(uint8_t*)0x7fff001fef67 = t388;
    *(uint8_t*)0x7fff001fef66 = t389;
    *(uint8_t*)0x7fff001fef65 = t390;
    *(uint8_t*)0x7fff001fef64 = t391;
    *(uint8_t*)0x7fff001fef63 = t392;
    *(uint8_t*)0x7fff001fef62 = t393;
    *(uint8_t*)0x7fff001fef61 = t394;
    *(uint64_t*)0x7fff001fef60 = v7518;

    // 0x14004d6e4: push rbx
    *(uint8_t*)0x7fff001fef5f = 0x51;
    *(uint8_t*)0x7fff001fef5e = 0xca;
    *(uint8_t*)0x7fff001fef5d = 0x6;
    *(uint8_t*)0x7fff001fef5c = 0xc9;
    *(uint8_t*)0x7fff001fef5b = 0xde;
    *(uint8_t*)0x7fff001fef5a = 0xe2;
    *(uint8_t*)0x7fff001fef59 = 0x5b;
    *(uint64_t*)0x7fff001fef58 = v7756;

    // 0x14004d715: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fef57 = 0x51;
    *(uint8_t*)0x7fff001fef56 = 0xca;
    *(uint8_t*)0x7fff001fef55 = 0x6;
    *(uint8_t*)0x7fff001fef54 = 0xc9;
    *(uint8_t*)0x7fff001fef53 = 0xde;
    *(uint8_t*)0x7fff001fef52 = 0xe2;
    *(uint8_t*)0x7fff001fef51 = 0x5b;
    *(uint64_t*)0x7fff001fef50 = v7897;

    // 0x14004d71d: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef4f = 0xc8;
    *(uint8_t*)0x7fff001fef4e = 0x7;
    *(uint8_t*)0x7fff001fef4d = 0xbd;
    *(uint8_t*)0x7fff001fef4c = 0x90;
    *(uint8_t*)0x7fff001fef4b = 0x99;
    *(uint8_t*)0x7fff001fef4a = 0x10;
    *(uint8_t*)0x7fff001fef49 = 0xee;
    *(uint64_t*)0x7fff001fef48 = v7954;

    // 0x14004d72b: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004d80c: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004d857: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004d91e: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x4;
    *(uint8_t*)0x7fff001fef19 = 0xd9;
    *(uint64_t*)0x7fff001fef18 = 0x14004d920;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v8012;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = 0x6e;
    *(uint8_t*)0x7fff001fef0e = 0xe;
    *(uint8_t*)0x7fff001fef0d = 0xf6;
    *(uint8_t*)0x7fff001fef0c = 0x51;
    *(uint8_t*)0x7fff001fef0b = 0x5c;
    *(uint8_t*)0x7fff001fef0a = 0x70;
    *(uint8_t*)0x7fff001fef09 = 0x10;
    *(uint64_t*)0x7fff001fef08 = v8065;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = 0x6a;
    *(uint8_t*)0x7fff001fef06 = 0x64;
    *(uint8_t*)0x7fff001fef05 = 0x12;
    *(uint8_t*)0x7fff001fef04 = 0x73;
    *(uint8_t*)0x7fff001fef03 = 0xef;
    *(uint8_t*)0x7fff001fef02 = 0xee;
    *(uint8_t*)0x7fff001fef01 = 0xf4;
    *(uint64_t*)0x7fff001fef00 = v7732;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0xff;
    *(uint8_t*)0x7fff001feefc = 0xff;
    *(uint8_t*)0x7fff001feefb = 0xff;
    *(uint8_t*)0x7fff001feefa = 0xff;
    *(uint8_t*)0x7fff001feef9 = 0xff;
    *(uint64_t*)0x7fff001feef8 = v8010;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = 0x6e;
    *(uint8_t*)0x7fff001feec6 = 0xe;
    *(uint8_t*)0x7fff001feec5 = 0xf6;
    *(uint8_t*)0x7fff001feec4 = 0x51;
    *(uint8_t*)0x7fff001feec3 = 0x5c;
    *(uint8_t*)0x7fff001feec2 = 0x70;
    *(uint8_t*)0x7fff001feec1 = 0x10;
    *(uint64_t*)0x7fff001feec0 = v8172;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8209;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = 0x16;
    *(uint8_t*)0x7fff001feeb6 = 0xe1;
    *(uint8_t*)0x7fff001feeb5 = 0x72;
    *(uint8_t*)0x7fff001feeb4 = 0x3a;
    *(uint8_t*)0x7fff001feeb3 = 0xc;
    *(uint8_t*)0x7fff001feeb2 = 0x47;
    *(uint8_t*)0x7fff001feeb1 = 0x6b;
    *(uint64_t*)0x7fff001feeb0 = v8222;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
