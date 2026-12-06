# Devirtualized pseudocode — chain driver_1403ea074

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea074` |
| seed | `0xb600e13344303643` |
| insns_emulated | `4000` |
| expected_insns | `1857` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1042` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1698 |
| raw mem_writes | 5916 |
| stmts after lifting | 3532 |
| constant-only writes before fold | 1920 |
| constant-only writes after fold  | 1920 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1198 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1401138e7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1044
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), v2531)
    t2 = zext<?>(v3932)
    t3 = concat(extract<63:8>(v3933), (extract<7:0>(v3932) + 0x52))
    t4 = (v5106 & v5091)
    t5 = (v5104 >> 0x1c)
    t6 = (v5115 & v5091)
    t7 = zext<?>(v5267)
    t8 = (v5309 >> 0x14)
    t9 = zext<?>(v5428)
   t10 = zext<?>(v5431)
   t11 = zext<?>(v5439)
   t12 = zext<?>(v5449)
   t13 = (v5457 >> 0x15)
   t14 = zext<?>(v5473)
   t15 = zext<?>(v5476)
   t16 = concat(0x0, (((~(v5486) & ~(v5490)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5520)
   t18 = (v5539 << 0x15)
   t19 = (v5450 | v5549)
   t20 = zext<?>(v5574)
   t21 = zext<?>(v5582)
   t22 = (v5597 >> 0x2a)
   t23 = zext<?>(v5606)
   t24 = zext<?>(v5609)
   t25 = concat(0x0, (((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v5672)
   t27 = concat(0x0, ((v5693 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5697)
   t29 = (v5724 >> 0x38)
   t30 = zext<?>(v5737)
   t31 = zext<?>(v5745)
   t32 = (v5886 >> 0x29)
   t33 = zext<?>(v5902)
   t34 = zext<?>(v5911)
   t35 = zext<?>(v5922)
   t36 = concat(extract<63:8>(v5888), v2531)
   t37 = (v6015 & v5556)
   t38 = zext<?>(v6032)
   t39 = (v6024 << 0x2a)
   t40 = (v6017 | v6040)
   t41 = (v6054 >> 0x3f)
   t42 = zext<?>(v6072)
   t43 = (v5884 >> 0x3e)
   t44 = concat(extract<63:8>(v6073), (((~(v6110) & ~(v6114)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v6122)
   t46 = zext<?>(v6129)
   t47 = concat(extract<63:8>(v6130), (((v5693 == 1) ? 0x1 : 0x0) & v5669))
   t48 = zext<?>(v6139)
   t49 = concat(extract<63:8>(v6140), ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669)))
   t50 = concat(extract<63:8>(v6130), ((v6162 == 1) ? 0x1 : 0x0))
   t51 = concat(extract<63:8>(v6130), (((v6162 == 1) ? 0x1 : 0x0) & ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669))))
   t52 = concat(extract<63:8>(v6130), ((((v6162 == 1) ? 0x1 : 0x0) & ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669))) | (((~(v6110) & ~(v6114)) == 1) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v6130), (((((v6162 == 1) ? 0x1 : 0x0) & ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669))) | (((~(v6110) & ~(v6114)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6056)))
   t54 = concat(extract<63:8>(v5923), 0x0)
   t55 = concat(0x0, (((((v6162 == 1) ? 0x1 : 0x0) & ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669))) | (((~(v6110) & ~(v6114)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6056)))
   t56 = zext<?>(v6253)
   t57 = (v6254 << 0x3f)
   t58 = ((extract<0:0>((v6047 >> 0x3f)) == 0) ? v6047 : (v6047 & (v6047 - 0x8000000000000000)))
   t59 = (v6264 | v6256)
   t60 = (v6294 - v6266)
   t61 = (v6286 + v6296)
   t62 = (v6325 + v6296)
   t63 = (v6354 + v6346)
   t64 = (v6378 ^ v6374)
   t65 = (v6380 * v6374)
   t66 = (v6391 >> 0x3c)
   t67 = (v6400 >> 0x20)
   t68 = (v6402 >> (zext<64>(extract<7:0>(v6393)) & 0x3f))
   t69 = (v6409 ^ v6387)
   t70 = (v6435 * v6374)
   t71 = (v6448 ^ v6446)
   t72 = (v6450 * v6446)
   t73 = (v6461 >> 0x3c)
   t74 = (v6470 >> 0x20)
   t75 = (v6472 >> (zext<64>(extract<7:0>(v6463)) & 0x3f))
   t76 = (v6479 ^ v6457)
   t77 = (v6486 * v6446)
   t78 = (v6493 ^ v6442)
   t79 = (v6504 ^ v6497)
   t80 = (v6515 ^ v6513)
   t81 = (v6517 * v6513)
   t82 = (v6528 >> 0x3c)
   t83 = (v6537 >> 0x20)
   t84 = (v6539 >> (zext<64>(extract<7:0>(v6530)) & 0x3f))
   t85 = (v6546 ^ v6524)
   t86 = (v6553 * v6513)
   t87 = (v6560 ^ v6442)
   t88 = (v6571 ^ v6564)
   t89 = (v6573 | v6506)
   t90 = concat(0x0, ((v6592 == 1) ? 0x1 : 0x0))
   t91 = (v6598 ^ v6596)
   t92 = (v6600 * v6596)
   t93 = (v6611 >> 0x3c)
   t94 = (v6620 >> 0x20)
   t95 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
   t96 = (v6629 ^ v6607)
   t97 = (v6646 * v6596)
   t98 = (v6653 ^ v6442)
   t99 = concat(0x0, ((v6672 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v6695)
  t101 = -(v6705)
  t102 = (v6726 - v6703)
  t103 = (v6747 * v6696)
  t104 = (v6777 - v6749)
  t105 = (v6791 ^ v6789)
  t106 = (v6793 * v6789)
  t107 = (v6804 >> 0x3c)
  t108 = (v6800 >> 0x20)
  t109 = (v6815 >> (zext<64>(extract<7:0>(v6808)) & 0x3f))
  t110 = (v6787 + 0x73ea)
  t111 = (v6822 ^ v6806)
  t112 = (v6852 * v6789)
  t113 = (v6859 ^ v6442)
  t114 = (v6870 + v6863)
  t115 = (v6872 * v6764)
  t116 = (v6910 - v6880)
  t117 = (v7141 - v6966)
  t118 = (v7342 - v7151)
  t119 = (v7364 + v7354)
  t120 = (v7712 - v7704)
  t121 = (v7714 + 0x1cf5c)
  t122 = (v7852 - v7352)
  t123 = (v7886 + v7878)
  t124 = (v7963 - v7913)
  t125 = (v8316 - v7352)
  t126 = (v8370 ^ v8366)
  t127 = (v8372 * v8366)
  t128 = (v8383 >> 0x3c)
  t129 = (v8392 >> 0x20)
  t130 = (v8394 >> (zext<64>(extract<7:0>(v8385)) & 0x3f))
  t131 = (v8408 + v8358)
  t132 = (v8401 ^ v8379)
  t133 = (v8418 * v8366)
  t134 = (v8431 ^ v8429)
  t135 = (v8433 * v8429)
  t136 = (v8444 >> 0x3c)
  t137 = (v8453 >> 0x20)
  t138 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t139 = (v8462 ^ v8440)
  t140 = (v8469 * v8429)
  t141 = (v8425 ^ v8476)
  t142 = (v8489 ^ v8487)
  t143 = (v8491 * v8487)
  t144 = (v8502 >> 0x3c)
  t145 = (v8511 >> 0x20)
  t146 = (v8513 >> (zext<64>(extract<7:0>(v8504)) & 0x3f))
  t147 = (v8527 ^ v8480)
  t148 = (v8520 ^ v8498)
  t149 = (v8536 * v8487)
  t150 = (v8543 ^ v8476)
  t151 = (v8554 ^ v8547)
  t152 = (v8556 | v8529)
  t153 = concat(extract<63:8>(v8585), ((v8590 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v8585), 0x0)
  t155 = (v8603 ^ v8601)
  t156 = (v8605 * v8601)
  t157 = (v8616 >> 0x3c)
  t158 = (v8625 >> 0x20)
  t159 = (v8627 >> (zext<64>(extract<7:0>(v8618)) & 0x3f))
  t160 = (v8634 ^ v8612)
  t161 = (v8641 * v8601)
  t162 = (v8648 ^ v8476)
  t163 = concat(0x0, ((v8667 == 1) ? 0x1 : 0x0))
  t164 = (v8368 ^ v8682)
  t165 = (v8684 * v8682)
  t166 = (v8695 >> 0x3c)
  t167 = (v8704 >> 0x20)
  t168 = (v8706 >> (zext<64>(extract<7:0>(v8697)) & 0x3f))
  t169 = (v8713 ^ v8691)
  t170 = (v8720 * v8682)
  t171 = (v8727 ^ v8476)
  t172 = (v8749 - v8751)
  t173 = (v8809 + v8801)
  t174 = (v8819 + v3091)
  t175 = (v8853 + v8876)
  t176 = (v8924 - v8916)
  t177 = (v8926 + v8934)
  t178 = (v8974 * v8936)
  t179 = (v8916 + v8976)
  t180 = (v8934 - v8980)
  t181 = (v8967 + v8988)
  t182 = (v8936 - v9008)
  t183 = (v9148 + v9140)
  t184 = (v9260 - v9262)
  t185 = (v9329 + v9262)
  t186 = (v9400 * v9374)
  t187 = zext<?>(v9614)
  t188 = zext<?>(v9622)
  t189 = zext<?>(v9627)
  t190 = zext<?>(v9647)
  t191 = zext<?>(v9655)
  t192 = (v9681 >> 0x1a)
  t193 = zext<?>(v9692)
  t194 = concat(0x0, (((~(v9709) & ~(v9713)) == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v9726) & ~(v9730)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v9734)
  t197 = zext<?>(v9737)
  t198 = zext<?>(v9748)
  t199 = zext<?>(v9757)
  t200 = (v9758 << 0x1a)
  t201 = (v9656 | v9768)
  t202 = zext<?>(v9782)
  t203 = zext<?>(v9790)
  t204 = (v9612 >> 0x34)
  t205 = zext<?>(v9816)
  t206 = concat(0x0, (((~(v9833) & ~(v9837)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v9841)
  t208 = concat(0x0, ((v9862 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v9866)
  t210 = zext<?>(v9874)
  t211 = concat(0x0, (((~(v9891) & ~(v9895)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v9899)
  t213 = zext<?>(v9908)
  t214 = concat(0x0, ((v9929 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v9933)
  t216 = zext<?>(v9941)
  t217 = zext<?>(v9949)
  t218 = zext<?>(v9958)
  t219 = zext<?>(v9967)
  t220 = zext<?>(v9976)
  t221 = (v9977 << 0x34)
  t222 = (v9775 & v9992)
  t223 = (v9994 | v9985)
  t224 = (v10008 * v3143)
  t225 = zext<?>(v10021)
  t226 = zext<?>(v10024)
  t227 = zext<?>(v10036)
  t228 = (v10045 - v10001)
  t229 = zext<?>(v10083)
  t230 = zext<?>(v10088)
  t231 = zext<?>(v10096)
  t232 = zext<?>(v10104)
  t233 = (v10112 >> 0x1a)
  t234 = zext<?>(v10121)
  t235 = zext<?>(v10124)
  t236 = zext<?>(v10132)
  t237 = zext<?>(v10135)
  t238 = concat(0x0, (((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((~(v10169) & ~(v10173)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v10177)
  t241 = zext<?>(v10188)
  t242 = zext<?>(v10197)
  t243 = (v10198 << 0x1a)
  t244 = (v10105 | v10208)
  t245 = zext<?>(v10224)
  t246 = zext<?>(v10232)
  t247 = (v10015 >> 0x34)
  t248 = zext<?>(v10249)
  t249 = concat(0x0, (((~(v10266) & ~(v10270)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v10274)
  t251 = concat(0x0, ((v10295 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v10299)
  t253 = zext<?>(v10307)
  t254 = concat(0x0, (((~(v10324) & ~(v10328)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v10332)
  t256 = zext<?>(v10341)
  t257 = concat(0x0, ((v10362 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v10366)
  t259 = zext<?>(v10374)
  t260 = zext<?>(v10382)
  t261 = zext<?>(v10391)
  t262 = zext<?>(v10400)
  t263 = zext<?>(v10409)
  t264 = (v10410 << 0x34)
  t265 = (v10215 & v10425)
  t266 = (v10427 | v10418)
  t267 = (v10434 - v10001)
  t268 = (v10449 + v10001)
  t269 = (v10441 - v10449)
  t270 = (v10461 - v10449)
  t271 = -(v10545)
  t272 = (v10555 * v6696)
  t273 = (v10563 - v10545)
  t274 = (v10559 + v10545)
  t275 = (v10565 - v10559)
  t276 = (v10557 - v10559)
  t277 = (v10623 * v10621)
  t278 = (v10621 + v10635)
  t279 = (v10643 + 0x1)
  t280 = (v11618 - v11632)
  t281 = (v11634 + v11625)
  t282 = (v11675 + v11667)
  t283 = (v11652 + v11667)
  t284 = (v11705 + v11697)
  t285 = (v11758 ^ v11754)
  t286 = (v11760 * v11754)
  t287 = (v11771 >> 0x3c)
  t288 = (v11780 >> 0x20)
  t289 = (v11782 >> (zext<64>(extract<7:0>(v11773)) & 0x3f))
  t290 = (v11756 ^ v11800)
  t291 = (v11802 * v11800)
  t292 = (v11813 >> 0x3c)
  t293 = (v11822 >> 0x20)
  t294 = (v11824 >> (zext<64>(extract<7:0>(v11815)) & 0x3f))
  t295 = zext<?>(v11838)
  t296 = zext<?>(v11846)
  t297 = zext<?>(v11851)
  t298 = zext<?>(v11859)
  t299 = zext<?>(v11864)
  t300 = concat(extract<63:8>(v11865), (extract<7:0>(v11864) ^ 0xa4))
  t301 = concat(extract<63:8>(v11865), ((extract<7:0>(v11864) ^ 0xa4) + 0xcb))
  t302 = (v11887 & 0xffffffffffffff00)
  t303 = zext<?>(v11897)
  t304 = (v11898 | v11889)
  t305 = (v11907 * v11900)
  t306 = (v11909 + v11667)
  t307 = (v11980 + v11982)
  t308 = (v11992 - v11982)
  t309 = (v12237 + v12235)
  t310 = (v12335 * v12333)
  t311 = (v12341 + v12337)
  t312 = (v12363 + v12355)
  t313 = (v12385 + v12377)
  t314 = (v12333 * v12399)
  t315 = (v12399 + v12405)
  t316 = (v12442 + v12434)
  t317 = (v12444 + 0x50adf)
  t318 = (v12474 + v12472)
  t319 = (v12401 + v3158)
  t320 = (v12544 + v12536)
  t321 = (v12546 + v8886)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v3104)
  t407 = extract<55:48>(v3104)
  t408 = extract<47:40>(v3104)
  t409 = extract<39:32>(v3104)
  t410 = extract<31:24>(v3104)
  t411 = extract<23:16>(v3104)
  t412 = extract<15:8>(v3104)
  t413 = extract<63:56>(v3117)
  t414 = extract<55:48>(v3117)
  t415 = extract<47:40>(v3117)
  t416 = extract<39:32>(v3117)
  t417 = extract<31:24>(v3117)
  t418 = extract<23:16>(v3117)
  t419 = extract<15:8>(v3117)
  t420 = extract<63:56>(v3130)
  t421 = extract<55:48>(v3130)
  t422 = extract<47:40>(v3130)
  t423 = extract<39:32>(v3130)
  t424 = extract<31:24>(v3130)
  t425 = extract<23:16>(v3130)
  t426 = extract<15:8>(v3130)
  t427 = extract<63:56>(v3143)
  t428 = extract<55:48>(v3143)
  t429 = extract<47:40>(v3143)
  t430 = extract<39:32>(v3143)
  t431 = extract<31:24>(v3143)
  t432 = extract<23:16>(v3143)
  t433 = extract<15:8>(v3143)
  t434 = extract<63:56>(v3171)
  t435 = extract<55:48>(v3171)
  t436 = extract<47:40>(v3171)
  t437 = extract<39:32>(v3171)
  t438 = extract<31:24>(v3171)
  t439 = extract<23:16>(v3171)
  t440 = extract<15:8>(v3171)
  t441 = extract<63:56>(v3197)
  t442 = extract<55:48>(v3197)
  t443 = extract<47:40>(v3197)
  t444 = extract<39:32>(v3197)
  t445 = extract<31:24>(v3197)
  t446 = extract<23:16>(v3197)
  t447 = extract<15:8>(v3197)
  t448 = extract<63:56>(v3210)
  t449 = extract<55:48>(v3210)
  t450 = extract<47:40>(v3210)
  t451 = extract<39:32>(v3210)
  t452 = extract<31:24>(v3210)
  t453 = extract<23:16>(v3210)
  t454 = extract<15:8>(v3210)
  t455 = extract<63:56>(v3223)
  t456 = extract<55:48>(v3223)
  t457 = extract<47:40>(v3223)
  t458 = extract<39:32>(v3223)
  t459 = extract<31:24>(v3223)
  t460 = extract<23:16>(v3223)
  t461 = extract<15:8>(v3223)
  t462 = extract<63:56>(v3236)
  t463 = extract<55:48>(v3236)
  t464 = extract<47:40>(v3236)
  t465 = extract<39:32>(v3236)
  t466 = extract<31:24>(v3236)
  t467 = extract<23:16>(v3236)
  t468 = extract<15:8>(v3236)
  t469 = extract<63:56>(v3249)
  t470 = extract<55:48>(v3249)
  t471 = extract<47:40>(v3249)
  t472 = extract<39:32>(v3249)
  t473 = extract<31:24>(v3249)
  t474 = extract<23:16>(v3249)
  t475 = extract<15:8>(v3249)
  t476 = (0xa27ae9c9 + extract<31:0>(v3197))
  t477 = extract<31:24>(v3932)
  t478 = extract<23:16>(v3932)
  t479 = extract<15:8>(v3932)
  t480 = extract<31:0>(v3941)
  t481 = extract<63:56>(v5122)
  t482 = extract<55:48>(v5122)
  t483 = extract<47:40>(v5122)
  t484 = extract<39:32>(v5122)
  t485 = extract<31:24>(v5122)
  t486 = extract<23:16>(v5122)
  t487 = extract<15:8>(v5122)
  t488 = extract<63:56>(v5108)
  t489 = extract<55:48>(v5108)
  t490 = extract<47:40>(v5108)
  t491 = extract<39:32>(v5108)
  t492 = extract<31:24>(v5108)
  t493 = extract<23:16>(v5108)
  t494 = extract<15:8>(v5108)
  t495 = extract<31:0>(v5250)
  t496 = extract<31:0>(v5426)
  t497 = (v5428 & 0x1fffff)
  t498 = (v5267 & 0x1fffff)
  t499 = extract<31:0>(v5459)
  t500 = (extract<31:0>(v5459) & 0x1fffff)
  t501 = (v5431 - v5439)
  t502 = (v5473 + extract<31:0>(v5494))
  t503 = extract<63:56>(v5556)
  t504 = extract<55:48>(v5556)
  t505 = extract<47:40>(v5556)
  t506 = extract<39:32>(v5556)
  t507 = extract<31:24>(v5556)
  t508 = extract<23:16>(v5556)
  t509 = extract<15:8>(v5556)
  t510 = (v5520 & 0x1fffff)
  t511 = extract<31:24>(v5582)
  t512 = extract<23:16>(v5582)
  t513 = extract<15:8>(v5582)
  t514 = extract<7:0>(v5582)
  t515 = extract<31:0>(v5599)
  t516 = (v5606 & 0x1fffff)
  t517 = extract<31:24>(v5609)
  t518 = extract<23:16>(v5609)
  t519 = extract<15:8>(v5609)
  t520 = extract<7:0>(v5609)
  t521 = (v5476 - v5574)
  t522 = (((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0)
  t523 = extract<31:0>(v5639)
  t524 = (((~(v5486) & ~(v5490)) == 1) ? 0x1 : 0x0)
  t525 = extract<31:0>(v5494)
  t526 = (v5672 & 0x1fffff)
  t527 = extract<31:0>(v5695)
  t528 = (v5697 & extract<31:0>(v5494))
  t529 = (v5737 | extract<31:0>(v5639))
  t530 = (v5902 + v5745)
  t531 = (v5911 & 0x1fffff)
  t532 = (0x1fffff & v5911)
  t533 = extract<31:0>(v6056)
  t534 = (v5609 - v5922)
  t535 = (v5745 & 0x1fffff)
  t536 = (((((v6162 == 1) ? 0x1 : 0x0) & ((((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0) | (((v5693 == 1) ? 0x1 : 0x0) & v5669))) | (((~(v6110) & ~(v6114)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6056))
  t537 = zext<?>(v6252)
  t538 = extract<63:56>(v6266)
  t539 = extract<55:48>(v6266)
  t540 = extract<47:40>(v6266)
  t541 = extract<39:32>(v6266)
  t542 = extract<31:24>(v6266)
  t543 = extract<23:16>(v6266)
  t544 = extract<15:8>(v6266)
  t545 = extract<63:56>(v6416)
  t546 = extract<55:48>(v6416)
  t547 = extract<47:40>(v6416)
  t548 = extract<39:32>(v6416)
  t549 = extract<31:24>(v6416)
  t550 = extract<23:16>(v6416)
  t551 = extract<15:8>(v6416)
  t552 = (v6657 - v6664)
  t553 = (extract<31:0>(v6693) & extract<31:0>(v6594))
  t554 = extract<63:56>(v6707)
  t555 = extract<55:48>(v6707)
  t556 = extract<47:40>(v6707)
  t557 = extract<39:32>(v6707)
  t558 = extract<31:24>(v6707)
  t559 = extract<23:16>(v6707)
  t560 = extract<15:8>(v6707)
  t561 = extract<63:56>(v6728)
  t562 = extract<55:48>(v6728)
  t563 = extract<47:40>(v6728)
  t564 = extract<39:32>(v6728)
  t565 = extract<31:24>(v6728)
  t566 = extract<23:16>(v6728)
  t567 = extract<15:8>(v6728)
  t568 = extract<63:56>(v6749)
  t569 = extract<55:48>(v6749)
  t570 = extract<47:40>(v6749)
  t571 = extract<39:32>(v6749)
  t572 = extract<31:24>(v6749)
  t573 = extract<23:16>(v6749)
  t574 = extract<15:8>(v6749)
  t575 = extract<63:56>(v6696)
  t576 = extract<55:48>(v6696)
  t577 = extract<47:40>(v6696)
  t578 = extract<39:32>(v6696)
  t579 = extract<31:24>(v6695)
  t580 = extract<23:16>(v6695)
  t581 = extract<15:8>(v6695)
  t582 = extract<63:56>(v6833)
  t583 = extract<55:48>(v6833)
  t584 = extract<47:40>(v6833)
  t585 = extract<39:32>(v6833)
  t586 = extract<31:24>(v6833)
  t587 = extract<23:16>(v6833)
  t588 = extract<15:8>(v6833)
  t589 = extract<63:56>(v7352)
  t590 = extract<55:48>(v7352)
  t591 = extract<47:40>(v7352)
  t592 = extract<39:32>(v7352)
  t593 = extract<31:24>(v7352)
  t594 = extract<23:16>(v7352)
  t595 = extract<15:8>(v7352)
  t596 = (v8652 - v8659)
  t597 = extract<63:56>(v8731)
  t598 = extract<55:48>(v8731)
  t599 = extract<47:40>(v8731)
  t600 = extract<39:32>(v8731)
  t601 = extract<31:24>(v8731)
  t602 = extract<23:16>(v8731)
  t603 = extract<15:8>(v8731)
  t604 = extract<63:56>(v8886)
  t605 = extract<55:48>(v8886)
  t606 = extract<47:40>(v8886)
  t607 = extract<39:32>(v8886)
  t608 = extract<31:24>(v8886)
  t609 = extract<23:16>(v8886)
  t610 = extract<15:8>(v8886)
  t611 = extract<63:56>(v9230)
  t612 = extract<55:48>(v9230)
  t613 = extract<47:40>(v9230)
  t614 = extract<39:32>(v9230)
  t615 = extract<31:24>(v9230)
  t616 = extract<23:16>(v9230)
  t617 = extract<15:8>(v9230)
  t618 = extract<63:56>(v9333)
  t619 = extract<55:48>(v9333)
  t620 = extract<47:40>(v9333)
  t621 = extract<39:32>(v9333)
  t622 = extract<31:24>(v9333)
  t623 = extract<23:16>(v9333)
  t624 = extract<15:8>(v9333)
  t625 = extract<63:56>(v9438)
  t626 = extract<55:48>(v9438)
  t627 = extract<47:40>(v9438)
  t628 = extract<39:32>(v9438)
  t629 = extract<31:24>(v9438)
  t630 = extract<23:16>(v9438)
  t631 = extract<15:8>(v9438)
  t632 = (0x73ea | extract<31:0>(v9612))
  t633 = extract<31:0>((v9374 + v9608))
  t634 = (v9622 - v9614)
  t635 = (v9622 & 0x3ffffff)
  t636 = (v9627 & 0x3ffffff)
  t637 = extract<31:0>(v9683)
  t638 = (0x73ea - v9647)
  t639 = (v9655 - v9647)
  t640 = (v9734 + extract<31:0>(v9715))
  t641 = (v9737 - v9692)
  t642 = (v9748 - extract<31:0>(v9732))
  t643 = (v9737 & 0x3ffffff)
  t644 = (v9757 & 0x3ffffff)
  t645 = extract<31:0>(v9798)
  t646 = -(v9782)
  t647 = (extract<31:0>(v9683) + extract<31:0>(v9715))
  t648 = (v9841 & 0x3ffffff)
  t649 = (extract<31:0>(v9864) & extract<31:0>(v9715))
  t650 = (v9866 | extract<31:0>(v9839))
  t651 = (v9790 - v9782)
  t652 = (v9692 + extract<31:0>(v9732))
  t653 = -(v9899)
  t654 = (v9908 & 0x3ffffff)
  t655 = (extract<31:0>(v9931) & extract<31:0>(v9732))
  t656 = (v9933 | extract<31:0>(v9897))
  t657 = (v9941 + v9816)
  t658 = (v9958 + v9874)
  t659 = (v9967 - v9949)
  t660 = extract<31:0>((v10019 + v10015))
  t661 = (0x73ea | extract<31:0>(v10015))
  t662 = (v10021 - v10024)
  t663 = extract<63:56>(v10047)
  t664 = extract<55:48>(v10047)
  t665 = extract<47:40>(v10047)
  t666 = extract<39:32>(v10047)
  t667 = extract<31:24>(v10047)
  t668 = extract<23:16>(v10047)
  t669 = extract<15:8>(v10047)
  t670 = extract<63:56>(v10068)
  t671 = extract<55:48>(v10068)
  t672 = extract<47:40>(v10068)
  t673 = extract<39:32>(v10068)
  t674 = extract<31:24>(v10068)
  t675 = extract<23:16>(v10068)
  t676 = extract<15:8>(v10068)
  t677 = extract<31:0>(v10015)
  t678 = (v10083 & 0x3ffffff)
  t679 = (v10021 & 0x3ffffff)
  t680 = (v10036 & 0x3ffffff)
  t681 = extract<31:0>(v10114)
  t682 = (v10121 & 0x3ffffff)
  t683 = (v10088 - v10096)
  t684 = (v10104 - v10096)
  t685 = (v10132 + extract<31:0>(v10158))
  t686 = (v10177 - v10135)
  t687 = (v10188 - extract<31:0>(v10175))
  t688 = (v10177 & 0x3ffffff)
  t689 = (v10197 & 0x3ffffff)
  t690 = extract<31:0>(v10240)
  t691 = (v10124 - v10224)
  t692 = extract<31:0>(v10158)
  t693 = (v10274 & 0x3ffffff)
  t694 = (extract<31:0>(v10297) & extract<31:0>(v10158))
  t695 = (v10299 | extract<31:0>(v10272))
  t696 = (v10232 - v10224)
  t697 = (v10135 + extract<31:0>(v10175))
  t698 = -(v10332)
  t699 = (v10341 & 0x3ffffff)
  t700 = (extract<31:0>(v10364) & extract<31:0>(v10175))
  t701 = (v10366 | extract<31:0>(v10330))
  t702 = (v10374 + v10249)
  t703 = (v10391 + v10307)
  t704 = (v10400 - v10382)
  t705 = extract<63:56>(v10495)
  t706 = extract<55:48>(v10495)
  t707 = extract<47:40>(v10495)
  t708 = extract<39:32>(v10495)
  t709 = extract<31:24>(v10495)
  t710 = extract<23:16>(v10495)
  t711 = extract<15:8>(v10495)
  t712 = extract<63:56>(v10701)
  t713 = extract<55:48>(v10701)
  t714 = extract<47:40>(v10701)
  t715 = extract<39:32>(v10701)
  t716 = extract<31:24>(v10701)
  t717 = extract<23:16>(v10701)
  t718 = extract<15:8>(v10701)
  t719 = extract<63:56>(v10742)
  t720 = extract<55:48>(v10742)
  t721 = extract<47:40>(v10742)
  t722 = extract<39:32>(v10742)
  t723 = extract<31:24>(v10742)
  t724 = extract<23:16>(v10742)
  t725 = extract<15:8>(v10742)
  t726 = extract<63:56>(v11209)
  t727 = extract<55:48>(v11209)
  t728 = extract<47:40>(v11209)
  t729 = extract<39:32>(v11209)
  t730 = extract<31:24>(v11209)
  t731 = extract<23:16>(v11209)
  t732 = extract<15:8>(v11209)
  t733 = extract<63:56>(v11433)
  t734 = extract<55:48>(v11433)
  t735 = extract<47:40>(v11433)
  t736 = extract<39:32>(v11433)
  t737 = extract<31:24>(v11433)
  t738 = extract<23:16>(v11433)
  t739 = extract<15:8>(v11433)
  t740 = extract<63:56>(v11446)
  t741 = extract<55:48>(v11446)
  t742 = extract<47:40>(v11446)
  t743 = extract<39:32>(v11446)
  t744 = extract<31:24>(v11446)
  t745 = extract<23:16>(v11446)
  t746 = extract<15:8>(v11446)
  t747 = extract<63:56>(v11459)
  t748 = extract<55:48>(v11459)
  t749 = extract<47:40>(v11459)
  t750 = extract<39:32>(v11459)
  t751 = extract<31:24>(v11459)
  t752 = extract<23:16>(v11459)
  t753 = extract<15:8>(v11459)
  t754 = extract<63:56>(v11472)
  t755 = extract<55:48>(v11472)
  t756 = extract<47:40>(v11472)
  t757 = extract<39:32>(v11472)
  t758 = extract<31:24>(v11472)
  t759 = extract<23:16>(v11472)
  t760 = extract<15:8>(v11472)
  t761 = extract<63:56>(v11498)
  t762 = extract<55:48>(v11498)
  t763 = extract<47:40>(v11498)
  t764 = extract<39:32>(v11498)
  t765 = extract<31:24>(v11498)
  t766 = extract<23:16>(v11498)
  t767 = extract<15:8>(v11498)
  t768 = extract<63:56>(v11511)
  t769 = extract<55:48>(v11511)
  t770 = extract<47:40>(v11511)
  t771 = extract<39:32>(v11511)
  t772 = extract<31:24>(v11511)
  t773 = extract<23:16>(v11511)
  t774 = extract<15:8>(v11511)
  t775 = extract<63:56>(v11524)
  t776 = extract<55:48>(v11524)
  t777 = extract<47:40>(v11524)
  t778 = extract<39:32>(v11524)
  t779 = extract<31:24>(v11524)
  t780 = extract<23:16>(v11524)
  t781 = extract<15:8>(v11524)
  t782 = (extract<31:0>(v11767) ^ extract<31:0>(v11789))
  t783 = (0x19b92e4d * v11838)
  t784 = (extract<31:0>(v11809) ^ extract<31:0>(v11831))
  t785 = (0x59d66973 * v11851)
  t786 = (v11859 ^ v11846)
  t787 = ((extract<7:0>(v11864) ^ 0xa4) + 0xcb)
  t788 = zext<?>(v11896)
  t789 = extract<63:56>(v11959)
  t790 = extract<55:48>(v11959)
  t791 = extract<47:40>(v11959)
  t792 = extract<39:32>(v11959)
  t793 = extract<31:24>(v11959)
  t794 = extract<23:16>(v11959)
  t795 = extract<15:8>(v11959)
  t796 = extract<63:56>(v12090)
  t797 = extract<55:48>(v12090)
  t798 = extract<47:40>(v12090)
  t799 = extract<39:32>(v12090)
  t800 = extract<31:24>(v12090)
  t801 = extract<23:16>(v12090)
  t802 = extract<15:8>(v12090)
  t803 = extract<7:0>(v12620)
  t804 = (0x2 * extract<7:0>(v12620))
  t805 = (0x3 * extract<7:0>(v12620))
  t806 = (0x4 * extract<7:0>(v12620))
  t807 = (0x5 * extract<7:0>(v12620))
  t808 = (0x6 * extract<7:0>(v12620))
  t809 = (0x7 * extract<7:0>(v12620))
  t810 = (0x8 * extract<7:0>(v12620))
  t811 = (0x9 * extract<7:0>(v12620))
  t812 = (0xa * extract<7:0>(v12620))
  t813 = (0xb * extract<7:0>(v12620))
  t814 = (0xc * extract<7:0>(v12620))
  t815 = (0xd * extract<7:0>(v12620))
  t816 = (0xe * extract<7:0>(v12620))
  t817 = (0xf * extract<7:0>(v12620))
  t818 = (0x10 * extract<7:0>(v12620))
  t819 = (0x11 * extract<7:0>(v12620))
  t820 = (0x12 * extract<7:0>(v12620))
  t821 = (0x13 * extract<7:0>(v12620))
  t822 = (0x14 * extract<7:0>(v12620))
  t823 = (0x15 * extract<7:0>(v12620))
  t824 = (0x16 * extract<7:0>(v12620))
  t825 = (0x17 * extract<7:0>(v12620))
  t826 = (0x18 * extract<7:0>(v12620))
  t827 = (0x19 * extract<7:0>(v12620))
  t828 = (0x1a * extract<7:0>(v12620))
  t829 = (0x1b * extract<7:0>(v12620))
  t830 = (0x1c * extract<7:0>(v12620))
  t831 = (0x1d * extract<7:0>(v12620))
  t832 = (0x1e * extract<7:0>(v12620))
  t833 = (0x1f * extract<7:0>(v12620))
  t834 = (0x20 * extract<7:0>(v12620))
  t835 = (0x21 * extract<7:0>(v12620))
  t836 = (0x22 * extract<7:0>(v12620))
  t837 = (0x23 * extract<7:0>(v12620))
  t838 = (0x24 * extract<7:0>(v12620))
  t839 = (0x25 * extract<7:0>(v12620))
  t840 = (0x26 * extract<7:0>(v12620))
  t841 = (0x27 * extract<7:0>(v12620))
  t842 = (0x28 * extract<7:0>(v12620))
  t843 = (0x29 * extract<7:0>(v12620))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d6d14: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410e7709: mov rbp, rsp
    rbp = v2770;

    // 0x1410e7718: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1410e7736: mov r13, r10
    r13 = v2792;

    // 0x1410e7757: mov rax, r10
    rax = v2792;

    // 0x1410e7787: or rcx, rax
    rcx = v2936;

    // 0x1410e77ea: or r9, rdx
    r9 = v3036;

    // 0x1410e77f1: mov rdx, rsi
    rdx = v3056;

    // 0x1410e77f4: mov r8, rsi
    r8 = v3056;

    // 0x1410e77fa: imul rdx, r9
    rdx = v3062;

    // 0x1410e7802: mov bl, byte ptr [r12 + 0x120]
    rbx = t1;

    // 0x1410e7810: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1410e781b: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1410e7827: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1410e7833: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1410e783f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1410e784b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1410e7853: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1410e785f: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1410e786e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1410e787a: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1410e7889: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1410e7898: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1410e78a7: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1410e78b3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1410e78d2: mov rsi, r8
    rsi = v3060;

    // 0x1410e78d5: mov rax, rdi
    rax = v3156;

    // 0x1410e78ef: imul rdi, r9
    rdi = v3311;

    // 0x1410e7922: mov r9, qword ptr [rbp - 0x188]
    r9 = v2884;

    // 0x1410e7959: add rsi, rdi
    rsi = v3446;

    // 0x1410e7966: mov rdx, r11
    rdx = v2794;

    // 0x1410e7976: sub rax, rsi
    rax = v3481;

    // 0x1410e7986: mov r11, qword ptr [rbp - 0x48]
    r11 = v2981;

    // 0x1410e798e: add rdi, rsi
    rdi = v3489;

    // 0x1410e79a5: mov rax, r8
    rax = v3542;

    // 0x1410e79b9: sub rsi, rcx
    rsi = v3559;

    // 0x1410e79cd: add r8, rcx
    r8 = v3424;

    // 0x1410e79d7: lea rcx, [rdi + rbp]
    rcx = v2782;

    // 0x1410e79f4: mov rdi, r10
    rdi = v2792;

    // 0x1410e7a2a: mov r11, r9
    r11 = v3410;

    // 0x1410e7a48: or r8, rcx
    r8 = v3742;

    // 0x1410e7a53: mov rcx, r9
    rcx = v3767;

    // 0x1410e7a59: mov rax, qword ptr [rbp - 0x30]
    rax = v3049;

    // 0x1410e7a5d: imul rcx, rax
    rcx = v3771;

    // 0x1410e7a97: or r8, rcx
    r8 = v3873;

    // 0x1410e7aa1: mov rcx, r9
    rcx = v3767;

    // 0x1410e7aa7: imul rcx, rax
    rcx = v3900;

    // 0x1410e7ab4: add ecx, dword ptr [rbp - 0xd8]
    rcx = t2;

    // 0x1410e7aba: add cl, 0x52
    rcx = t3;

    // 0x1410e7ac7: mov r8, rdi
    r8 = v3651;

    // 0x1410e7ae8: mov rdi, rsi
    rdi = v3995;

    // 0x1410e7b0a: or r9, rdi
    r9 = v4062;

    // 0x1410e7b18: mov rcx, rdi
    rcx = v4087;

    // 0x1410e7b1e: imul rcx, rax
    rcx = v4091;

    // 0x1410e7b6c: or r8, rcx
    r8 = v4221;

    // 0x1410e7b76: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3158;

    // 0x1410e7b7a: mov rsi, rcx
    rsi = v4246;

    // 0x1410e7b83: imul rdi, rax
    rdi = v4258;

    // 0x1410e7ba2: mov rdi, rax
    rdi = v4290;

    // 0x1410e7ba8: mov r11, rdi
    r11 = v4294;

    // 0x1410e7bae: mov r13, qword ptr [rbp - 0x60]
    r13 = v3184;

    // 0x1410e7bbf: mov r15, r10
    r15 = v4314;

    // 0x1410e7bc2: xor r15, r14
    r15 = v4316;

    // 0x1410e7bc9: mov rcx, r15
    rcx = v4327;

    // 0x1410e7bd0: mov rbx, r15
    rbx = v4327;

    // 0x1410e7bf8: mov r15, r10
    r15 = v4314;

    // 0x1410e7bfb: xor r15, r14
    r15 = v4377;

    // 0x1410e7c02: mov rcx, r15
    rcx = v4388;

    // 0x1410e7c09: mov r11, r15
    r11 = v4388;

    // 0x1410e7c34: mov r15, r10
    r15 = v4314;

    // 0x1410e7c37: xor r15, rbx
    r15 = v4444;

    // 0x1410e7c3e: mov rcx, r15
    rcx = v4455;

    // 0x1410e7c4c: mov r12, r15
    r12 = v4455;

    // 0x1410e7c8c: or rcx, r14
    rcx = v4437;

    // 0x1410e7ca3: xor r10, r14
    r10 = v4588;

    // 0x1410e7caa: mov rcx, r10
    rcx = v4597;

    // 0x1410e7cb1: mov r15, r10
    r15 = v4597;

    // 0x1410e7cf9: imul r9, r10
    r9 = v4358;

    // 0x1410e7cfd: mov r11, r10
    r11 = v4693;

    // 0x1410e7d03: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3011;

    // 0x1410e7d1b: sub r8, rcx
    r8 = v4729;

    // 0x1410e7d2b: mov r9, qword ptr [rbp - 0x48]
    r9 = v2981;

    // 0x1410e7d33: add r14, rcx
    r14 = v4716;

    // 0x1410e7d63: imul r8, r10
    r8 = v4788;

    // 0x1410e7d82: sub rcx, rdi
    rcx = v4846;

    // 0x1410e7d96: mov r10, r9
    r10 = v4755;

    // 0x1410e7d99: add r12, rdi
    r12 = v4854;

    // 0x1410e7da9: mov r9, qword ptr [rbp - 0x170]
    r9 = v3280;

    // 0x1410e7de7: imul rsi, r11
    rsi = v4919;

    // 0x1410e7dff: lea rsi, [r8 + rax]
    rsi = v4929;

    // 0x1410e7e13: mov rcx, qword ptr [rbp - 8]
    rcx = v3282;

    // 0x1410e7e1e: sub rcx, rdi
    rcx = v5012;

    // 0x1410e7e21: mov rdx, rcx
    rdx = v5024;

    // 0x1410e7e34: add r8, rax
    r8 = v5044;

    // 0x1410e7e37: add r8, rdi
    r8 = v5052;

    // 0x1410e7e3f: add r8, rcx
    r8 = v5060;

    // 0x1410e7e4e: mov r8, r13
    r8 = v4312;

    // 0x1410e7e51: mov rbx, r13
    rbx = v4312;

    // 0x1410e7e57: mov r11, qword ptr [rbp - 0x58]
    r11 = v3143;

    // 0x1410e7e5b: mov rdx, r11
    rdx = v5104;

    // 0x1410e7e5e: and rdx, rax
    rdx = t4;

    // 0x1410e7e61: shr r11, 0x1c
    r11 = t5;

    // 0x1410e7e65: and r11, rax
    r11 = t6;

    // 0x1410e7e7d: mov rax, rbx
    rax = v5097;

    // 0x1410e7e96: mov rcx, rbx
    rcx = v5193;

    // 0x1410e7e9d: mov r10, r8
    r10 = v5147;

    // 0x1410e7eaf: add r10, rax
    r10 = v5178;

    // 0x1410e7eb2: mov rdi, r10
    rdi = v5230;

    // 0x1410e7eb5: add r10, rcx
    r10 = v5199;

    // 0x1410e7ebb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3236;

    // 0x1410e7ec3: lea ecx, [r10 + rsi]
    rcx = t7;

    // 0x1410e7ec7: mov r13d, ecx
    r13 = t7;

    // 0x1410e7eca: sub ecx, edx
    rcx = t7;

    // 0x1410e7ecc: mov r15, rcx
    r15 = v5272;

    // 0x1410e7ee6: mov rdi, rsi
    rdi = v5250;

    // 0x1410e7ee9: shr rdi, 0x14
    rdi = t8;

    // 0x1410e7eed: mov rax, r10
    rax = v5240;

    // 0x1410e7ef7: lea rcx, [r14 + rbp]
    rcx = v2782;

    // 0x1410e7f06: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3542;

    // 0x1410e7f15: lea rdx, [r12 + rbp]
    rdx = v2782;

    // 0x1410e7f35: mov rdi, rsi
    rdi = v5250;

    // 0x1410e7f38: mov r12d, edi
    r12 = t9;

    // 0x1410e7f3b: and r12d, r11d
    r12 = t10;

    // 0x1410e7f3e: and r13d, r11d
    r13 = t11;

    // 0x1410e7f41: mov rdx, r15
    rdx = v5280;

    // 0x1410e7f44: and edx, r11d
    rdx = t12;

    // 0x1410e7f47: mov r14, rsi
    r14 = v5250;

    // 0x1410e7f4a: shr r14, 0x15
    r14 = t13;

    // 0x1410e7f52: lea ecx, [rax + r14]
    rcx = t14;

    // 0x1410e7f56: and r14d, r11d
    r14 = t15;

    // 0x1410e7f61: seta sil
    rsi = t16;

    // 0x1410e7f73: add ecx, esi
    rcx = t17;

    // 0x1410e7f75: mov r13d, ecx
    r13 = t17;

    // 0x1410e7f78: sub ecx, r10d
    rcx = t17;

    // 0x1410e7f7b: sub ecx, r15d
    rcx = t17;

    // 0x1410e7f7e: mov r15d, ecx
    r15 = t17;

    // 0x1410e7f81: shl rcx, 0x15
    rcx = t18;

    // 0x1410e7f85: or rdx, rcx
    rdx = t19;

    // 0x1410e7f8f: and r13d, r11d
    r13 = t20;

    // 0x1410e7f92: and r15d, r11d
    r15 = t21;

    // 0x1410e7f9c: mov rdx, rdi
    rdx = v5426;

    // 0x1410e7f9f: shr rdx, 0x2a
    rdx = t22;

    // 0x1410e7fa3: mov ecx, edx
    rcx = t23;

    // 0x1410e7fa5: and ecx, r11d
    rcx = t24;

    // 0x1410e7fb1: seta r15b
    r15 = t25;

    // 0x1410e7fbc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3588;

    // 0x1410e7fc3: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3609;

    // 0x1410e7fca: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3636;

    // 0x1410e7fdb: add eax, esi
    rax = t26;

    // 0x1410e7fe4: sete cl
    rcx = t27;

    // 0x1410e7fe7: mov edi, ecx
    rdi = t28;

    // 0x1410e7ff7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3184;

    // 0x1410e8006: mov rax, qword ptr [rbp - 0x58]
    rax = v3143;

    // 0x1410e800a: shr rax, 0x38
    rax = t29;

    // 0x1410e8015: and edi, esi
    rdi = t30;

    // 0x1410e8017: or edi, r15d
    rdi = t31;

    // 0x1410e801a: mov r15, r9
    r15 = v5302;

    // 0x1410e8025: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v5208;

    // 0x1410e8032: mov r14, qword ptr [rbp - 0x198]
    r14 = v5284;

    // 0x1410e8068: mov r14, qword ptr [rbp - 0x28]
    r14 = v3236;

    // 0x1410e806c: mov rax, r14
    rax = v5884;

    // 0x1410e806f: shr rax, 0x29
    rax = t32;

    // 0x1410e8076: add edx, r15d
    rdx = t33;

    // 0x1410e8079: add edx, edi
    rdx = t34;

    // 0x1410e807b: mov ecx, edx
    rcx = t34;

    // 0x1410e807d: and ecx, r11d
    rcx = t35;

    // 0x1410e808e: mov al, byte ptr [rbp - 0xa8]
    rax = t36;

    // 0x1410e8094: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3749;

    // 0x1410e8098: mov r12, qword ptr [rbp - 0x120]
    r12 = v3781;

    // 0x1410e80ce: and r10, qword ptr [rbp - 0x1b0]
    r10 = t37;

    // 0x1410e80d5: sub edx, eax
    rdx = t34;

    // 0x1410e80d7: and r11d, edx
    r11 = t38;

    // 0x1410e80da: shl rdx, 0x2a
    rdx = t39;

    // 0x1410e80de: or r10, rdx
    r10 = t40;

    // 0x1410e80e1: mov rdx, r14
    rdx = v5884;

    // 0x1410e80e4: shr rdx, 0x3f
    rdx = t41;

    // 0x1410e80ef: xor edx, r9d
    rdx = t42;

    // 0x1410e80f2: shr r14, 0x3e
    r14 = t43;

    // 0x1410e80fc: xor r14d, edx
    r14 = t42;

    // 0x1410e8102: seta dl
    rdx = t44;

    // 0x1410e8105: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3880;

    // 0x1410e810c: mov r13, qword ptr [rbp - 0x40]
    r13 = v3908;

    // 0x1410e8110: mov r12d, dword ptr [rbp - 0xc8]
    r12 = t45;

    // 0x1410e811c: mov esi, dword ptr [rbp - 0x88]
    rsi = t46;

    // 0x1410e8122: and sil, byte ptr [rbp - 0x158]
    rsi = t47;

    // 0x1410e8129: mov r12d, dword ptr [rbp - 0x15c]
    r12 = t48;

    // 0x1410e8130: or r12b, sil
    r12 = t49;

    // 0x1410e8133: add r15d, edi
    r15 = t31;

    // 0x1410e813d: sete sil
    rsi = t50;

    // 0x1410e8141: and sil, r12b
    rsi = t51;

    // 0x1410e8144: or sil, dl
    rsi = t52;

    // 0x1410e8147: xor sil, r14b
    rsi = t53;

    // 0x1410e814d: seta cl
    rcx = t54;

    // 0x1410e8150: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4069;

    // 0x1410e8157: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4099;

    // 0x1410e817d: xor al, sil
    rax = t55;

    // 0x1410e8180: movzx eax, al
    rax = t56;

    // 0x1410e8183: shl rax, 0x3f
    rax = t57;

    // 0x1410e8187: btr r10, 0x3f
    r10 = t58;

    // 0x1410e818c: or r10, rax
    r10 = t59;

    // 0x1410e8199: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3464;

    // 0x1410e81b0: mov rax, qword ptr [rbp - 0x68]
    rax = v3158;

    // 0x1410e81b4: sub rax, r10
    rax = t60;

    // 0x1410e81be: add rcx, rax
    rcx = t61;

    // 0x1410e81ce: add rdx, rax
    rdx = t62;

    // 0x1410e81d1: mov r15, qword ptr [rbp - 0x20]
    r15 = v3011;

    // 0x1410e81d9: sub rdx, rcx
    rdx = v6332;

    // 0x1410e81e6: add rax, rdx
    rax = t63;

    // 0x1410e81e9: lea rdx, [r10 + rcx]
    rdx = v6266;

    // 0x1410e81ed: mov r10, qword ptr [rbp - 0x48]
    r10 = v2981;

    // 0x1410e81f5: mov r8, rax
    r8 = v6368;

    // 0x1410e8202: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3130;

    // 0x1410e8209: mov rdi, r9
    rdi = v6376;

    // 0x1410e820c: xor rdi, rsi
    rdi = t64;

    // 0x1410e820f: imul rdi, rsi
    rdi = t65;

    // 0x1410e8213: mov rcx, rdi
    rcx = v6387;

    // 0x1410e8216: shr rcx, 0x3c
    rcx = t66;

    // 0x1410e821a: mov rax, rdi
    rax = v6387;

    // 0x1410e821d: shr rax, 0x20
    rax = t67;

    // 0x1410e8221: shr rax, cl
    rax = t68;

    // 0x1410e8224: add r8, rdx
    r8 = v6364;

    // 0x1410e822e: xor rax, rdi
    rax = t69;

    // 0x1410e8231: imul rax, rsi
    rax = t70;

    // 0x1410e823f: mov rsi, r9
    rsi = v6376;

    // 0x1410e8242: xor rsi, rdx
    rsi = t71;

    // 0x1410e8245: imul rsi, rdx
    rsi = t72;

    // 0x1410e8249: mov rcx, rsi
    rcx = v6457;

    // 0x1410e824c: shr rcx, 0x3c
    rcx = t73;

    // 0x1410e8250: mov rdi, rsi
    rdi = v6457;

    // 0x1410e8253: shr rdi, 0x20
    rdi = t74;

    // 0x1410e8257: shr rdi, cl
    rdi = t75;

    // 0x1410e825a: xor rdi, rsi
    rdi = t76;

    // 0x1410e825d: imul rdi, rdx
    rdi = t77;

    // 0x1410e8261: xor rdi, rax
    rdi = t78;

    // 0x1410e826e: xor rsi, rdi
    rsi = t79;

    // 0x1410e827b: mov rdi, r9
    rdi = v6376;

    // 0x1410e827e: xor rdi, rdx
    rdi = t80;

    // 0x1410e8281: imul rdi, rdx
    rdi = t81;

    // 0x1410e8285: mov rcx, rdi
    rcx = v6524;

    // 0x1410e8288: shr rcx, 0x3c
    rcx = t82;

    // 0x1410e828c: mov r8, rdi
    r8 = v6524;

    // 0x1410e828f: shr r8, 0x20
    r8 = t83;

    // 0x1410e8293: shr r8, cl
    r8 = t84;

    // 0x1410e8296: xor r8, rdi
    r8 = t85;

    // 0x1410e8299: imul r8, rdx
    r8 = t86;

    // 0x1410e829d: xor r8, rax
    r8 = t87;

    // 0x1410e82aa: xor rcx, r8
    rcx = t88;

    // 0x1410e82af: or rcx, rsi
    rcx = t89;

    // 0x1410e82b2: sete dl
    rdx = t90;

    // 0x1410e82bf: mov rdi, r9
    rdi = v6376;

    // 0x1410e82c2: xor rdi, rsi
    rdi = t91;

    // 0x1410e82c5: imul rdi, rsi
    rdi = t92;

    // 0x1410e82c9: mov rcx, rdi
    rcx = v6607;

    // 0x1410e82cc: shr rcx, 0x3c
    rcx = t93;

    // 0x1410e82d0: mov r8, rdi
    r8 = v6607;

    // 0x1410e82d3: shr r8, 0x20
    r8 = t94;

    // 0x1410e82d7: shr r8, cl
    r8 = t95;

    // 0x1410e82da: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4228;

    // 0x1410e82e1: mov r11, qword ptr [rbp - 0x90]
    r11 = v4266;

    // 0x1410e82f2: xor r8, rdi
    r8 = t96;

    // 0x1410e82f5: imul r8, rsi
    r8 = t97;

    // 0x1410e82f9: xor r8, rax
    r8 = t98;

    // 0x1410e8309: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5336;

    // 0x1410e830d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5365;

    // 0x1410e8321: sete sil
    rsi = t99;

    // 0x1410e8325: and esi, edx
    rsi = t100;

    // 0x1410e8327: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3223;

    // 0x1410e832e: mov r8, rcx
    r8 = v6703;

    // 0x1410e8331: neg r8
    r8 = t101;

    // 0x1410e833b: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3249;

    // 0x1410e8342: sub rdx, rcx
    rdx = t102;

    // 0x1410e834c: mov rcx, rdx
    rcx = v6728;

    // 0x1410e834f: imul rcx, rsi
    rcx = t103;

    // 0x1410e835a: mov rdi, rsi
    rdi = v6696;

    // 0x1410e8364: mov rdx, r8
    rdx = v6707;

    // 0x1410e8367: sub rdx, rcx
    rdx = t104;

    // 0x1410e836a: mov r8, rdx
    r8 = v6779;

    // 0x1410e8377: mov rsi, r9
    rsi = v6376;

    // 0x1410e837a: xor rsi, rdx
    rsi = t105;

    // 0x1410e837d: imul rsi, rdx
    rsi = t106;

    // 0x1410e8381: mov rcx, rsi
    rcx = v6800;

    // 0x1410e8384: mov r9, rsi
    r9 = v6800;

    // 0x1410e8387: shr rcx, 0x3c
    rcx = t107;

    // 0x1410e838b: shr rsi, 0x20
    rsi = t108;

    // 0x1410e838f: shr rsi, cl
    rsi = t109;

    // 0x1410e8392: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5382;

    // 0x1410e8399: mov r11, qword ptr [rbp - 0x80]
    r11 = v5409;

    // 0x1410e839d: add r8, qword ptr [r11 + rcx]
    r8 = t110;

    // 0x1410e83a8: xor rsi, r9
    rsi = t111;

    // 0x1410e83ab: imul rsi, rdx
    rsi = t112;

    // 0x1410e83af: xor rsi, rax
    rsi = t113;

    // 0x1410e83bc: add rdx, rsi
    rdx = t114;

    // 0x1410e83bf: imul rdx, rdi
    rdx = t115;

    // 0x1410e83c6: mov r13, r14
    r13 = v6275;

    // 0x1410e83c9: mov r11, r15
    r11 = v6340;

    // 0x1410e83cf: mov r8, rax
    r8 = v6890;

    // 0x1410e83e3: sub rbx, rdx
    rbx = t116;

    // 0x1410e83f0: mov r9, qword ptr [rbp - 0x60]
    r9 = v3184;

    // 0x1410e83f4: mov rdi, r9
    rdi = v6922;

    // 0x1410e83f7: xor rdi, rsi
    rdi = v6920;

    // 0x1410e83fe: mov rcx, rdi
    rcx = v6933;

    // 0x1410e8405: mov rax, rdi
    rax = v6933;

    // 0x1410e8413: add rbx, rdx
    rbx = v6880;

    // 0x1410e8427: mov rdi, r9
    rdi = v6922;

    // 0x1410e842a: xor rdi, rsi
    rdi = v6985;

    // 0x1410e8431: mov rcx, rdi
    rcx = v6996;

    // 0x1410e8438: mov rdx, rdi
    rdx = v6996;

    // 0x1410e8456: mov rdi, r9
    rdi = v6922;

    // 0x1410e8459: xor rdi, rsi
    rdi = v7043;

    // 0x1410e8460: mov rcx, rdi
    rcx = v7054;

    // 0x1410e8467: mov r8, rdi
    r8 = v7054;

    // 0x1410e8495: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4693;

    // 0x1410e8499: mov r8, r15
    r8 = v6340;

    // 0x1410e84ad: sub rdi, rbx
    rdi = t117;

    // 0x1410e84b0: mov r14, rbx
    r14 = v6966;

    // 0x1410e84b7: mov rbx, rdi
    rbx = v7153;

    // 0x1410e84ca: mov rdi, r9
    rdi = v6922;

    // 0x1410e84cd: mov r11, r9
    r11 = v6922;

    // 0x1410e84d0: xor rdi, rsi
    rdi = v7168;

    // 0x1410e84d7: mov rcx, rdi
    rcx = v7181;

    // 0x1410e84de: mov r9, rdi
    r9 = v7181;

    // 0x1410e84ef: mov rsi, r15
    rsi = v6340;

    // 0x1410e8513: mov r8, rdx
    r8 = v7253;

    // 0x1410e8524: mov rsi, r11
    rsi = v7172;

    // 0x1410e8527: xor rsi, rdx
    rsi = v7273;

    // 0x1410e852e: mov rcx, rsi
    rcx = v7284;

    // 0x1410e8535: mov rdi, rsi
    rdi = v7284;

    // 0x1410e8550: mov rax, rdi
    rax = v7324;

    // 0x1410e8553: sub rax, r14
    rax = t118;

    // 0x1410e8556: mov r12, r14
    r12 = v7151;

    // 0x1410e8559: sub rax, rbx
    rax = v7344;

    // 0x1410e855c: mov r14, rbx
    r14 = v7157;

    // 0x1410e8569: add rbx, rax
    rbx = t119;

    // 0x1410e8576: mov rax, qword ptr [rbp - 0x168]
    rax = v3651;

    // 0x1410e857d: mov rdi, rax
    rdi = v7376;

    // 0x1410e8587: mov rcx, rdi
    rcx = v7387;

    // 0x1410e858e: mov rdx, rdi
    rdx = v7387;

    // 0x1410e85a2: mov r11, rax
    r11 = v7376;

    // 0x1410e85a5: mov r15, rax
    r15 = v7376;

    // 0x1410e85af: mov rcx, r11
    rcx = v7429;

    // 0x1410e85b6: mov rax, r11
    rax = v7429;

    // 0x1410e85e8: mov rdi, r15
    rdi = v7420;

    // 0x1410e85f2: mov rcx, rdi
    rcx = v7507;

    // 0x1410e85f9: mov r9, rdi
    r9 = v7507;

    // 0x1410e8600: shr r9, cl
    r9 = v7522;

    // 0x1410e8624: mov r9, r15
    r9 = v7420;

    // 0x1410e862e: mov rcx, r9
    rcx = v7574;

    // 0x1410e8635: mov r11, r9
    r11 = v7574;

    // 0x1410e8659: mov rsi, rbx
    rsi = v7366;

    // 0x1410e8660: mov r11, r10
    r11 = v6366;

    // 0x1410e8669: mov r10, r14
    r10 = v7362;

    // 0x1410e8678: mov r13, rsi
    r13 = v7639;

    // 0x1410e8683: add rdi, r12
    rdi = v7352;

    // 0x1410e8690: sub r14, rdi
    r14 = t120;

    // 0x1410e8693: add r14, 0x1cf5c
    r14 = t121;

    // 0x1410e86b1: mov r8, rsi
    r8 = v7761;

    // 0x1410e86be: mov rsi, r15
    rsi = v7420;

    // 0x1410e86c8: mov rcx, rsi
    rcx = v7776;

    // 0x1410e86cf: mov r9, rsi
    r9 = v7776;

    // 0x1410e86f4: mov rax, r9
    rax = v7834;

    // 0x1410e86f7: sub rax, r12
    rax = t122;

    // 0x1410e86fa: sub rax, r10
    rax = v7854;

    // 0x1410e86fd: sub rax, r13
    rax = v7862;

    // 0x1410e8700: sub rax, r14
    rax = v7870;

    // 0x1410e870d: add r10, rax
    r10 = t123;

    // 0x1410e871c: add rdi, rax
    rdi = v7704;

    // 0x1410e8729: mov rdx, r15
    rdx = v7420;

    // 0x1410e872c: mov rbx, r15
    rbx = v7420;

    // 0x1410e8736: mov rcx, rbx
    rcx = v7934;

    // 0x1410e873d: mov rsi, rbx
    rsi = v7934;

    // 0x1410e8751: sub r12, rdi
    r12 = t124;

    // 0x1410e8765: mov r11, r15
    r11 = v7420;

    // 0x1410e876f: mov rcx, r11
    rcx = v7995;

    // 0x1410e8776: mov rbx, r11
    rbx = v7995;

    // 0x1410e87a8: mov rcx, r15
    rcx = v8060;

    // 0x1410e87af: mov r11, r15
    r11 = v8060;

    // 0x1410e87b6: shr r11, cl
    r11 = v8075;

    // 0x1410e87cd: mov r15, rdx
    r15 = v7923;

    // 0x1410e87d7: mov rcx, r15
    rcx = v8118;

    // 0x1410e87de: mov r13, r15
    r13 = v8118;

    // 0x1410e880f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3464;

    // 0x1410e8820: mov r15, qword ptr [rbp - 0x18]
    r15 = v3542;

    // 0x1410e8850: mov rcx, rdx
    rcx = v8258;

    // 0x1410e8857: mov rax, rdx
    rax = v8258;

    // 0x1410e8872: mov rsi, rax
    rsi = v8298;

    // 0x1410e8875: sub rsi, qword ptr [rbp - 0x28]
    rsi = t125;

    // 0x1410e8879: sub rsi, qword ptr [rbp - 0x40]
    rsi = v8318;

    // 0x1410e887d: sub rsi, qword ptr [rbp - 0x38]
    rsi = v8326;

    // 0x1410e8881: sub rsi, r14
    rsi = v8334;

    // 0x1410e8884: sub rsi, r10
    rsi = v8342;

    // 0x1410e8887: sub rsi, r12
    rsi = v8350;

    // 0x1410e8894: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3197;

    // 0x1410e889b: mov r13, rdi
    r13 = v8368;

    // 0x1410e889e: xor r13, rbx
    r13 = t126;

    // 0x1410e88a1: imul r13, rbx
    r13 = t127;

    // 0x1410e88a5: mov rcx, r13
    rcx = v8379;

    // 0x1410e88a8: shr rcx, 0x3c
    rcx = t128;

    // 0x1410e88ac: mov r11, r13
    r11 = v8379;

    // 0x1410e88af: shr r11, 0x20
    r11 = t129;

    // 0x1410e88b3: shr r11, cl
    r11 = t130;

    // 0x1410e88c0: add r8, rsi
    r8 = t131;

    // 0x1410e88c3: xor r11, r13
    r11 = t132;

    // 0x1410e88c6: imul r11, rbx
    r11 = t133;

    // 0x1410e88d4: mov r13, rdi
    r13 = v8368;

    // 0x1410e88d7: xor r13, rbx
    r13 = t134;

    // 0x1410e88da: imul r13, rbx
    r13 = t135;

    // 0x1410e88de: mov rcx, r13
    rcx = v8440;

    // 0x1410e88e1: shr rcx, 0x3c
    rcx = t136;

    // 0x1410e88e5: mov rsi, r13
    rsi = v8440;

    // 0x1410e88e8: shr rsi, 0x20
    rsi = t137;

    // 0x1410e88ec: shr rsi, cl
    rsi = t138;

    // 0x1410e88ef: xor rsi, r13
    rsi = t139;

    // 0x1410e88f2: imul rsi, rbx
    rsi = t140;

    // 0x1410e88f6: xor r11, rsi
    r11 = t141;

    // 0x1410e8903: mov rax, rdi
    rax = v8368;

    // 0x1410e8906: xor rax, rbx
    rax = t142;

    // 0x1410e8909: imul rax, rbx
    rax = t143;

    // 0x1410e890d: mov rcx, rax
    rcx = v8498;

    // 0x1410e8910: shr rcx, 0x3c
    rcx = t144;

    // 0x1410e8914: mov r13, rax
    r13 = v8498;

    // 0x1410e8917: shr r13, 0x20
    r13 = t145;

    // 0x1410e891b: shr r13, cl
    r13 = t146;

    // 0x1410e8928: xor rcx, r11
    rcx = t147;

    // 0x1410e892b: xor r13, rax
    r13 = t148;

    // 0x1410e892e: imul r13, rbx
    r13 = t149;

    // 0x1410e8932: xor r13, rsi
    r13 = t150;

    // 0x1410e893f: xor rax, r13
    rax = t151;

    // 0x1410e894d: or rax, rcx
    rax = t152;

    // 0x1410e8950: sete al
    rax = t153;

    // 0x1410e8953: and al, r15b
    rax = t154;

    // 0x1410e8960: mov rbx, rdi
    rbx = v8368;

    // 0x1410e8963: xor rbx, r11
    rbx = t155;

    // 0x1410e8966: imul rbx, r11
    rbx = t156;

    // 0x1410e896a: mov rcx, rbx
    rcx = v8612;

    // 0x1410e896d: shr rcx, 0x3c
    rcx = t157;

    // 0x1410e8971: mov r13, rbx
    r13 = v8612;

    // 0x1410e8974: shr r13, 0x20
    r13 = t158;

    // 0x1410e8978: shr r13, cl
    r13 = t159;

    // 0x1410e897b: xor r13, rbx
    r13 = t160;

    // 0x1410e897e: imul r13, r11
    r13 = t161;

    // 0x1410e8982: xor r13, rsi
    r13 = t162;

    // 0x1410e8998: sete r15b
    r15 = t163;

    // 0x1410e89ac: xor rdi, rax
    rdi = t164;

    // 0x1410e89af: imul rdi, rax
    rdi = t165;

    // 0x1410e89b3: mov rcx, rdi
    rcx = v8691;

    // 0x1410e89b6: shr rcx, 0x3c
    rcx = t166;

    // 0x1410e89ba: mov rbx, rdi
    rbx = v8691;

    // 0x1410e89bd: shr rbx, 0x20
    rbx = t167;

    // 0x1410e89c1: shr rbx, cl
    rbx = t168;

    // 0x1410e89c4: xor rbx, rdi
    rbx = t169;

    // 0x1410e89c7: imul rbx, rax
    rbx = t170;

    // 0x1410e89cb: xor rbx, rsi
    rbx = t171;

    // 0x1410e89d5: mov rax, rbx
    rax = v8731;

    // 0x1410e89d8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7352;

    // 0x1410e89dc: sub rax, rsi
    rax = t172;

    // 0x1410e89df: sub rax, qword ptr [rbp - 0x40]
    rax = v8753;

    // 0x1410e89e3: sub rax, qword ptr [rbp - 0x38]
    rax = v8761;

    // 0x1410e89e7: sub rax, r14
    rax = v8769;

    // 0x1410e89ea: sub rax, r10
    rax = v8777;

    // 0x1410e89ed: sub rax, r12
    rax = v8785;

    // 0x1410e89f0: sub rax, r8
    rax = v8793;

    // 0x1410e89fd: add rcx, rax
    rcx = t173;

    // 0x1410e8a00: mov r10, rsi
    r10 = v8751;

    // 0x1410e8a03: add r10, qword ptr [rbp - 0x190]
    r10 = t174;

    // 0x1410e8a0a: add r10, qword ptr [rbp - 0x80]
    r10 = v8821;

    // 0x1410e8a0e: add r10, qword ptr [rbp - 0x78]
    r10 = v8829;

    // 0x1410e8a12: add r10, r12
    r10 = v8837;

    // 0x1410e8a15: add r10, r8
    r10 = v8845;

    // 0x1410e8a2d: add r10, rax
    r10 = t175;

    // 0x1410e8a30: add r10, rcx
    r10 = v8878;

    // 0x1410e8a41: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3464;

    // 0x1410e8a4f: mov r8, qword ptr [rbp - 0x128]
    r8 = v3104;

    // 0x1410e8a56: sub r8, rax
    r8 = t176;

    // 0x1410e8a63: add r8, rsi
    r8 = t177;

    // 0x1410e8a68: mov rdi, rdx
    rdi = v8907;

    // 0x1410e8a71: mov r9, qword ptr [rbp - 8]
    r9 = v6678;

    // 0x1410e8a75: mov rdx, r9
    rdx = v8963;

    // 0x1410e8a7b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6696;

    // 0x1410e8a82: imul rcx, r8
    rcx = t178;

    // 0x1410e8a86: add rax, rcx
    rax = t179;

    // 0x1410e8a89: sub rsi, rax
    rsi = t180;

    // 0x1410e8a8c: add rdx, rsi
    rdx = t181;

    // 0x1410e8a97: add rcx, rdx
    rcx = v8976;

    // 0x1410e8a9a: sub r8, rcx
    r8 = t182;

    // 0x1410e8aa5: mov rdi, r9
    rdi = v8963;

    // 0x1410e8aab: add rdi, rsi
    rdi = v8988;

    // 0x1410e8aae: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7123;

    // 0x1410e8ab2: or rsi, qword ptr [rbp - 0x20]
    rsi = v7253;

    // 0x1410e8ab6: mov rcx, rsi
    rcx = v9060;

    // 0x1410e8ab9: mov rbx, rsi
    rbx = v9060;

    // 0x1410e8ac4: sub rdi, rcx
    rdi = v9050;

    // 0x1410e8ac7: sub rdi, rdx
    rdi = v9086;

    // 0x1410e8aca: add rdx, rax
    rdx = v8980;

    // 0x1410e8acd: sub r8, rcx
    r8 = v9016;

    // 0x1410e8ad0: add rdx, rcx
    rdx = v9102;

    // 0x1410e8ad3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7730;

    // 0x1410e8ade: sub r8, rdi
    r8 = v9110;

    // 0x1410e8ae1: add rdx, rdi
    rdx = v9118;

    // 0x1410e8aee: add rax, rdx
    rax = t183;

    // 0x1410e8af1: mov rdx, rax
    rdx = v9150;

    // 0x1410e8af4: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7805;

    // 0x1410e8afb: mov rax, r10
    rax = v9160;

    // 0x1410e8afe: mov r9, qword ptr [rbp - 0x90]
    r9 = v8216;

    // 0x1410e8b05: or rax, r9
    rax = v9164;

    // 0x1410e8b0f: mov r14, qword ptr [rbp - 0x48]
    r14 = v8563;

    // 0x1410e8b13: or r15, r14
    r15 = v9184;

    // 0x1410e8b16: mov rcx, r15
    rcx = v9186;

    // 0x1410e8b20: or rcx, rax
    rcx = v9166;

    // 0x1410e8b27: mov r11, rcx
    r11 = v9206;

    // 0x1410e8b2e: add rdx, r8
    rdx = v9158;

    // 0x1410e8b41: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3117;

    // 0x1410e8b48: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3210;

    // 0x1410e8b4f: sub rcx, rdx
    rcx = t184;

    // 0x1410e8b55: mov r13, qword ptr [rbp - 0x150]
    r13 = v3036;

    // 0x1410e8b5c: or rdi, r13
    rdi = v9279;

    // 0x1410e8b5f: or rdi, rbx
    rdi = v9281;

    // 0x1410e8b6e: or rax, r11
    rax = v9315;

    // 0x1410e8b71: imul rax, rcx
    rax = v9264;

    // 0x1410e8b75: add rax, rdx
    rax = t185;

    // 0x1410e8b7f: mov rdi, r10
    rdi = v9160;

    // 0x1410e8b82: or rdi, rsi
    rdi = v9126;

    // 0x1410e8b85: mov rax, rdi
    rax = v9354;

    // 0x1410e8b8f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3143;

    // 0x1410e8bb3: add rax, r11
    rax = v9374;

    // 0x1410e8bc0: imul rcx, r11
    rcx = t186;

    // 0x1410e8bc4: add rcx, rdx
    rcx = v9402;

    // 0x1410e8bcb: add rax, rcx
    rax = v9392;

    // 0x1410e8bce: sub rdx, rcx
    rdx = v9382;

    // 0x1410e8bd5: add rdx, rax
    rdx = v9418;

    // 0x1410e8bed: mov r8, qword ptr [rbp - 0x170]
    r8 = v3280;

    // 0x1410e8c04: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v4646;

    // 0x1410e8c0b: or r10, qword ptr [rbp - 0x1d8]
    r10 = v4568;

    // 0x1410e8c1b: or rdi, r9
    rdi = v9164;

    // 0x1410e8c22: or r13, qword ptr [rbp - 0x20]
    r13 = v9279;

    // 0x1410e8c26: or r13, r14
    r13 = v9521;

    // 0x1410e8c29: or r13, rdi
    r13 = v9528;

    // 0x1410e8c2c: or r13, rsi
    r13 = v9535;

    // 0x1410e8c2f: imul r13, r8
    r13 = v9461;

    // 0x1410e8c61: add r13, rdx
    r13 = v9559;

    // 0x1410e8c6b: mov r13, qword ptr [rbp - 8]
    r13 = v6678;

    // 0x1410e8c72: mov r8, r11
    r8 = v9374;

    // 0x1410e8c75: or eax, r8d
    rax = t187;

    // 0x1410e8c78: lea r15d, [r11 + r13]
    r15 = t188;

    // 0x1410e8c7c: mov ecx, r15d
    rcx = t188;

    // 0x1410e8c7f: sub r15d, eax
    r15 = t189;

    // 0x1410e8c8c: and ecx, eax
    rcx = t190;

    // 0x1410e8c8e: and r15d, eax
    r15 = t191;

    // 0x1410e8ca0: mov r9, r8
    r9 = v9612;

    // 0x1410e8ca3: shr r9, 0x1a
    r9 = t192;

    // 0x1410e8caa: or eax, r9d
    rax = t193;

    // 0x1410e8cb2: seta r10b
    r10 = t194;

    // 0x1410e8cbb: seta bl
    rbx = t195;

    // 0x1410e8cbe: lea ecx, [r9 + r13]
    rcx = t196;

    // 0x1410e8cc2: add ecx, r10d
    rcx = t197;

    // 0x1410e8cc5: mov r14d, ecx
    r14 = t197;

    // 0x1410e8cc8: sub ecx, eax
    rcx = t198;

    // 0x1410e8cca: sub ecx, ebx
    rcx = t199;

    // 0x1410e8ccc: mov esi, ecx
    rsi = t199;

    // 0x1410e8cce: shl rcx, 0x1a
    rcx = t200;

    // 0x1410e8cd2: or r15, rcx
    r15 = t201;

    // 0x1410e8cd5: and r14d, edi
    r14 = t202;

    // 0x1410e8cd8: and esi, edi
    rsi = t203;

    // 0x1410e8cda: shr r8, 0x34
    r8 = t204;

    // 0x1410e8cde: mov rdx, qword ptr [rbp - 8]
    rdx = v6678;

    // 0x1410e8ce8: or edi, r8d
    rdi = t205;

    // 0x1410e8cf0: seta cl
    rcx = t206;

    // 0x1410e8cf3: add r9d, r10d
    r9 = t207;

    // 0x1410e8d00: sete r11b
    r11 = t208;

    // 0x1410e8d04: and r11d, r10d
    r11 = t209;

    // 0x1410e8d07: or r11d, ecx
    r11 = t210;

    // 0x1410e8d0f: seta cl
    rcx = t211;

    // 0x1410e8d12: add eax, ebx
    rax = t212;

    // 0x1410e8d14: neg eax
    rax = t213;

    // 0x1410e8d1d: sete sil
    rsi = t214;

    // 0x1410e8d21: and esi, ebx
    rsi = t215;

    // 0x1410e8d23: or esi, ecx
    rsi = t216;

    // 0x1410e8d25: add esi, edi
    rsi = t217;

    // 0x1410e8d27: add r8d, edx
    r8 = t218;

    // 0x1410e8d2a: add r8d, r11d
    r8 = t219;

    // 0x1410e8d2d: sub r8d, esi
    r8 = t220;

    // 0x1410e8d30: shl r8, 0x34
    r8 = t221;

    // 0x1410e8d3e: and r15, rax
    r15 = t222;

    // 0x1410e8d41: or r15, r8
    r15 = t223;

    // 0x1410e8d47: imul r12, qword ptr [rbp - 0x58]
    r12 = t224;

    // 0x1410e8d4c: mov rcx, qword ptr [rbp - 8]
    rcx = v6678;

    // 0x1410e8d50: lea eax, [rcx + r12]
    rax = t225;

    // 0x1410e8d54: or ecx, r12d
    rcx = t226;

    // 0x1410e8d57: mov rsi, rcx
    rsi = v10025;

    // 0x1410e8d5a: mov ecx, eax
    rcx = t225;

    // 0x1410e8d5c: sub eax, esi
    rax = t227;

    // 0x1410e8d5e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3171;

    // 0x1410e8d65: sub rsi, r15
    rsi = t228;

    // 0x1410e8d6f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9288;

    // 0x1410e8d73: imul rdi, rsi
    rdi = v10047;

    // 0x1410e8d7b: mov esi, r12d
    rsi = t229;

    // 0x1410e8d83: and esi, edi
    rsi = t230;

    // 0x1410e8d85: and ecx, edi
    rcx = t231;

    // 0x1410e8d87: and eax, edi
    rax = t232;

    // 0x1410e8d89: mov r8, r12
    r8 = v10015;

    // 0x1410e8d8c: shr r8, 0x1a
    r8 = t233;

    // 0x1410e8d90: mov r10d, r8d
    r10 = t234;

    // 0x1410e8d93: and r10d, edi
    r10 = t235;

    // 0x1410e8d96: lea edi, [r8 + r13]
    rdi = t236;

    // 0x1410e8d9a: or r8d, r13d
    r8 = t237;

    // 0x1410e8da2: seta r9b
    r9 = t238;

    // 0x1410e8daa: seta bl
    rbx = t239;

    // 0x1410e8dad: add edi, r9d
    rdi = t240;

    // 0x1410e8db0: mov r11d, edi
    r11 = t240;

    // 0x1410e8db3: sub edi, r8d
    rdi = t241;

    // 0x1410e8db6: sub edi, ebx
    rdi = t242;

    // 0x1410e8db8: mov r14d, edi
    r14 = t242;

    // 0x1410e8dbb: shl rdi, 0x1a
    rdi = t243;

    // 0x1410e8dbf: or rax, rdi
    rax = t244;

    // 0x1410e8dc7: and r11d, ecx
    r11 = t245;

    // 0x1410e8dca: and r14d, ecx
    r14 = t246;

    // 0x1410e8dcd: shr r12, 0x34
    r12 = t247;

    // 0x1410e8dd3: or ecx, r12d
    rcx = t248;

    // 0x1410e8ddb: seta dil
    rdi = t249;

    // 0x1410e8ddf: add r13d, r9d
    r13 = t250;

    // 0x1410e8deb: sete sil
    rsi = t251;

    // 0x1410e8def: and esi, r9d
    rsi = t252;

    // 0x1410e8df2: or esi, edi
    rsi = t253;

    // 0x1410e8df9: seta dil
    rdi = t254;

    // 0x1410e8dfd: add r8d, ebx
    r8 = t255;

    // 0x1410e8e00: neg r8d
    r8 = t256;

    // 0x1410e8e0d: sete r9b
    r9 = t257;

    // 0x1410e8e11: and r9d, ebx
    r9 = t258;

    // 0x1410e8e14: or r9d, edi
    r9 = t259;

    // 0x1410e8e17: add r9d, ecx
    r9 = t260;

    // 0x1410e8e1a: add edx, r12d
    rdx = t261;

    // 0x1410e8e1d: add edx, esi
    rdx = t262;

    // 0x1410e8e1f: sub edx, r9d
    rdx = t263;

    // 0x1410e8e22: shl rdx, 0x34
    rdx = t264;

    // 0x1410e8e30: and rax, rcx
    rax = t265;

    // 0x1410e8e33: or rax, rdx
    rax = t266;

    // 0x1410e8e36: sub rax, r15
    rax = t267;

    // 0x1410e8e39: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10068;

    // 0x1410e8e3d: lea rcx, [rsi + r15]
    rcx = t268;

    // 0x1410e8e41: sub rax, rsi
    rax = t269;

    // 0x1410e8e44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10047;

    // 0x1410e8e4b: sub rdx, rsi
    rdx = t270;

    // 0x1410e8e56: add rcx, rax
    rcx = v10451;

    // 0x1410e8e59: sub rdx, rax
    rdx = v10463;

    // 0x1410e8e61: add rdx, rcx
    rdx = v10475;

    // 0x1410e8e86: mov r8, qword ptr [rbp - 0x68]
    r8 = v3158;

    // 0x1410e8e90: mov rax, qword ptr [rbp - 0x60]
    rax = v3184;

    // 0x1410e8e94: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6266;

    // 0x1410e8e9b: sub rax, rsi
    rax = t271;

    // 0x1410e8e9e: mov rcx, rax
    rcx = v10547;

    // 0x1410e8ea1: mov rdi, rax
    rdi = v10547;

    // 0x1410e8ea4: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t272;

    // 0x1410e8eac: mov rdx, r12
    rdx = v10535;

    // 0x1410e8eaf: sub rdx, rsi
    rdx = t273;

    // 0x1410e8eb2: lea rax, [rcx + rsi]
    rax = t274;

    // 0x1410e8eb6: sub rdx, rcx
    rdx = t275;

    // 0x1410e8eb9: sub rdi, rcx
    rdi = t276;

    // 0x1410e8ec4: add rax, rdx
    rax = v10573;

    // 0x1410e8ec7: sub rdi, rdx
    rdi = v10583;

    // 0x1410e8eca: mov r9, rdi
    r9 = v10603;

    // 0x1410e8ecd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3197;

    // 0x1410e8ed4: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9354;

    // 0x1410e8ee9: mov rdx, rsi
    rdx = v10613;

    // 0x1410e8eec: imul rdx, rcx
    rdx = t277;

    // 0x1410e8efe: add rdx, r10
    rdx = v10625;

    // 0x1410e8f01: add rcx, rdx
    rcx = t278;

    // 0x1410e8f04: inc rcx
    rcx = t279;

    // 0x1410e8f0f: sub r10, rcx
    r10 = v10631;

    // 0x1410e8f12: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9186;

    // 0x1410e8f1d: or rdx, qword ptr [rbp - 0x20]
    rdx = v7253;

    // 0x1410e8f21: or rdx, qword ptr [rbp - 0x38]
    rdx = v9503;

    // 0x1410e8f25: or rdx, qword ptr [rbp - 0x30]
    rdx = v7123;

    // 0x1410e8f2d: add r9, rax
    r9 = v10595;

    // 0x1410e8f42: add rax, rsi
    rax = v10613;

    // 0x1410e8f45: add rax, rcx
    rax = v10726;

    // 0x1410e8f48: add r10, rax
    r10 = v10734;

    // 0x1410e8f52: mov r15, qword ptr [rbp - 0x168]
    r15 = v3651;

    // 0x1410e8f66: mov r9, rdx
    r9 = v10784;

    // 0x1410e8f6d: mov rdi, r15
    rdi = v10763;

    // 0x1410e8f74: mov rdx, r12
    rdx = v10535;

    // 0x1410e8f7d: mov rcx, r8
    rcx = v10525;

    // 0x1410e8f9c: mov r8, r12
    r8 = v10535;

    // 0x1410e8fa3: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v2825;

    // 0x1410e8fbe: mov rdx, r9
    rdx = v10881;

    // 0x1410e8fd3: mov r13, rcx
    r13 = v10830;

    // 0x1410e8ff0: mov rsi, r13
    rsi = v10968;

    // 0x1410e901f: mov r13, r12
    r13 = v10535;

    // 0x1410e9065: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v5072;

    // 0x1410e906c: mov r11, qword ptr [rbp - 0x100]
    r11 = v6416;

    // 0x1410e90c6: mov rax, qword ptr [rbp - 0x68]
    rax = v3158;

    // 0x1410e90e3: mov r8, qword ptr [rbp - 0x180]
    r8 = v2673;

    // 0x1410e90ea: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8886;

    // 0x1410e90f1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9230;

    // 0x1410e90f9: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9333;

    // 0x1410e9104: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9438;

    // 0x1410e9112: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9589;

    // 0x1410e9120: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10495;

    // 0x1410e912e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10701;

    // 0x1410e9139: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10742;

    // 0x1410e915d: mov rcx, qword ptr [rbp - 8]
    rcx = v10784;

    // 0x1410e9182: mov r13, qword ptr [rbp - 0x178]
    r13 = v3223;

    // 0x1410e9189: sub rdx, r13
    rdx = t280;

    // 0x1410e918c: add rdx, rax
    rdx = t281;

    // 0x1410e91a0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6890;

    // 0x1410e91ab: mov r12, qword ptr [rbp - 0x108]
    r12 = v6707;

    // 0x1410e91b2: sub r12, rdx
    r12 = v11665;

    // 0x1410e91bf: add rax, r12
    rax = t282;

    // 0x1410e91c7: add rcx, r12
    rcx = t283;

    // 0x1410e91ca: sub rcx, rax
    rcx = v11689;

    // 0x1410e91d7: add rsi, rcx
    rsi = t284;

    // 0x1410e91df: add rdx, rax
    rdx = v11685;

    // 0x1410e91e2: add rdx, rsi
    rdx = v11715;

    // 0x1410e91e5: mov r10, qword ptr [rbp - 0x38]
    r10 = v9503;

    // 0x1410e91e9: or r10, qword ptr [rbp - 0x48]
    r10 = v8563;

    // 0x1410e91ed: lea rdi, [rdx + r13]
    rdi = v11632;

    // 0x1410e91fe: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3197;

    // 0x1410e9205: mov r9, r14
    r9 = v11756;

    // 0x1410e9208: xor r9, r8
    r9 = t285;

    // 0x1410e920b: imul r9, r8
    r9 = t286;

    // 0x1410e920f: mov rcx, r9
    rcx = v11767;

    // 0x1410e9212: shr rcx, 0x3c
    rcx = t287;

    // 0x1410e9216: mov r11, r9
    r11 = v11767;

    // 0x1410e9219: shr r11, 0x20
    r11 = t288;

    // 0x1410e921d: shr r11, cl
    r11 = t289;

    // 0x1410e922e: xor r14, r10
    r14 = t290;

    // 0x1410e9231: imul r14, r10
    r14 = t291;

    // 0x1410e9235: mov rcx, r14
    rcx = v11809;

    // 0x1410e9238: shr rcx, 0x3c
    rcx = t292;

    // 0x1410e923c: mov rbx, r14
    rbx = v11809;

    // 0x1410e923f: shr rbx, 0x20
    rbx = t293;

    // 0x1410e9243: shr rbx, cl
    rbx = t294;

    // 0x1410e9246: xor r9d, r11d
    r9 = t295;

    // 0x1410e9249: imul r8d, r9d
    r8 = t296;

    // 0x1410e924d: xor r14d, ebx
    r14 = t297;

    // 0x1410e9250: imul r10d, r14d
    r10 = t298;

    // 0x1410e9254: xor r10d, r8d
    r10 = t299;

    // 0x1410e9257: xor r10b, 0xa4
    r10 = t300;

    // 0x1410e925b: add r10b, 0xcb
    r10 = t301;

    // 0x1410e925f: mov rcx, r13
    rcx = v11632;

    // 0x1410e9262: and rcx, 0xffffffffffffff00
    rcx = t302;

    // 0x1410e9269: movzx r8d, r10b
    r8 = t303;

    // 0x1410e926d: or r8, rcx
    r8 = t304;

    // 0x1410e927a: imul rcx, r8
    rcx = t305;

    // 0x1410e927e: add rcx, r12
    rcx = t306;

    // 0x1410e9281: sub rcx, rax
    rcx = v11913;

    // 0x1410e9284: sub rcx, rsi
    rcx = v11921;

    // 0x1410e9287: add rdi, rdx
    rdi = v11744;

    // 0x1410e928a: sub rcx, rdx
    rcx = v11929;

    // 0x1410e928d: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8675;

    // 0x1410e9298: add rcx, rdi
    rcx = v11937;

    // 0x1410e929b: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1410e92aa: mov rdx, r13
    rdx = v11632;

    // 0x1410e92ad: mov rax, qword ptr [rbp - 0x120]
    rax = v6749;

    // 0x1410e92b4: add rdx, rax
    rdx = t307;

    // 0x1410e92b7: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6728;

    // 0x1410e92be: sub rcx, rax
    rcx = t308;

    // 0x1410e92c1: mov rsi, qword ptr [rbp - 0x118]
    rsi = v6833;

    // 0x1410e92c8: mov rax, rsi
    rax = v12002;

    // 0x1410e92cf: add rdx, rax
    rdx = v11984;

    // 0x1410e92d2: sub rcx, rax
    rcx = v11994;

    // 0x1410e92d5: sub rsi, rax
    rsi = v12002;

    // 0x1410e92d8: mov rax, qword ptr [rbp - 0x80]
    rax = v9060;

    // 0x1410e92e0: add rdx, rax
    rdx = v12010;

    // 0x1410e92e3: sub rsi, rax
    rsi = v12026;

    // 0x1410e92e6: sub rcx, rax
    rcx = v12018;

    // 0x1410e92e9: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7730;

    // 0x1410e92f4: add rdx, rsi
    rdx = v12040;

    // 0x1410e92f7: sub rcx, rsi
    rcx = v12056;

    // 0x1410e92ff: add rcx, rdx
    rcx = v12070;

    // 0x1410e9314: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3091;

    // 0x1410e931e: mov r8, qword ptr [rbp - 0x20]
    r8 = v7253;

    // 0x1410e9326: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7834;

    // 0x1410e932d: sub rdx, rcx
    rdx = v12127;

    // 0x1410e9345: add rax, rcx
    rax = v12123;

    // 0x1410e9352: sub rcx, rax
    rcx = v12159;

    // 0x1410e935d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8298;

    // 0x1410e9364: sub rdx, rax
    rdx = v12173;

    // 0x1410e9367: sub rdx, rcx
    rdx = v12175;

    // 0x1410e936a: mov rsi, rdx
    rsi = v12183;

    // 0x1410e937a: mov r10, qword ptr [rbp - 0x48]
    r10 = v8563;

    // 0x1410e9382: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8731;

    // 0x1410e9389: sub rsi, rax
    rsi = v12209;

    // 0x1410e938c: sub rsi, rcx
    rsi = v12211;

    // 0x1410e938f: sub rsi, rdx
    rsi = v12219;

    // 0x1410e9392: mov r9, rsi
    r9 = v12227;

    // 0x1410e939f: add rsi, r9
    rsi = t309;

    // 0x1410e93a2: add rax, rdi
    rax = v12111;

    // 0x1410e93a5: add rax, rcx
    rax = v12247;

    // 0x1410e93a8: add rax, rdx
    rax = v12255;

    // 0x1410e93bc: add rcx, rsi
    rcx = v12273;

    // 0x1410e93e3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6696;

    // 0x1410e93f4: imul r9, rdx
    r9 = t310;

    // 0x1410e9402: add rax, r9
    rax = t311;

    // 0x1410e9409: sub r9, rax
    r9 = v12337;

    // 0x1410e9416: add rcx, r9
    rcx = t312;

    // 0x1410e941e: sub r9, rcx
    r9 = v12355;

    // 0x1410e942b: add rsi, r9
    rsi = t313;

    // 0x1410e943c: imul rdx, rdi
    rdx = t314;

    // 0x1410e9440: sub r9, rsi
    r9 = v12377;

    // 0x1410e9443: add rdi, r9
    rdi = t315;

    // 0x1410e944a: mov rbx, qword ptr [rbp - 0x128]
    rbx = v9166;

    // 0x1410e9451: or rbx, r10
    rbx = v12203;

    // 0x1410e9454: sub r9, rdi
    r9 = v12405;

    // 0x1410e9461: add r8, r9
    r8 = t316;

    // 0x1410e9464: add r8, 0x50adf
    r8 = t317;

    // 0x1410e946f: sub r9, r8
    r9 = v12434;

    // 0x1410e9472: mov r10, r9
    r10 = v12464;

    // 0x1410e947f: add r9, r10
    r9 = t318;

    // 0x1410e9486: add rdx, qword ptr [rbp - 0x68]
    rdx = t319;

    // 0x1410e948a: add rdx, rax
    rdx = v12488;

    // 0x1410e948d: add rdx, rcx
    rdx = v12496;

    // 0x1410e9490: add rdx, rsi
    rdx = v12504;

    // 0x1410e9493: add rdx, rdi
    rdx = v12512;

    // 0x1410e9496: add rdx, r8
    rdx = v12520;

    // 0x1410e9499: add rdx, r9
    rdx = v12528;

    // 0x1410e94a6: add rax, rdx
    rax = t320;

    // 0x1410e94a9: add rax, qword ptr [rbp - 0x28]
    rax = t321;

    // 0x1410e94b4: pop rbp
    rbp = v2057;

    // 0x140399e4d: mov rsp, r12
    rsp = v11967;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11446;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11459;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11472;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11498;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11511;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11524;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11959;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12090;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399e5d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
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
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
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
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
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
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ea08b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d6d25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d6d36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410e7708: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410e7743: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x4;

    // 0x1410e775e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2884;

    // 0x1410e7765: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e7768: mov dword ptr [rbp - 0xbc], r14d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x18;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x180000;

    // 0x1410e7794: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae9dfe0943675d11;

    // 0x1410e77aa: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae9dfe0943675d12;

    // 0x1410e77b0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2981;

    // 0x1410e77c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc8a546b5f8f03acc;

    // 0x1410e77c8: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3011;

    // 0x1410e77d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc8a546b5f8f03acb;

    // 0x1410e77e3: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v3036;

    // 0x1410e77fe: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3049;

    // 0x1410e7814: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x67;
    *(uint8_t*)0x7fff001feca6 = 0xb8;
    *(uint8_t*)0x7fff001feca5 = 0x18;
    *(uint8_t*)0x7fff001feca4 = 0x7;
    *(uint8_t*)0x7fff001feca3 = 0x2a;
    *(uint8_t*)0x7fff001feca2 = 0x73;
    *(uint8_t*)0x7fff001feca1 = 0x48;
    *(uint64_t*)0x7fff001feca0 = v3091;

    // 0x1410e7820: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t406;
    *(uint8_t*)0x7fff001fed0e = t407;
    *(uint8_t*)0x7fff001fed0d = t408;
    *(uint8_t*)0x7fff001fed0c = t409;
    *(uint8_t*)0x7fff001fed0b = t410;
    *(uint8_t*)0x7fff001fed0a = t411;
    *(uint8_t*)0x7fff001fed09 = t412;
    *(uint64_t*)0x7fff001fed08 = v3104;

    // 0x1410e782c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t413;
    *(uint8_t*)0x7fff001fecfe = t414;
    *(uint8_t*)0x7fff001fecfd = t415;
    *(uint8_t*)0x7fff001fecfc = t416;
    *(uint8_t*)0x7fff001fecfb = t417;
    *(uint8_t*)0x7fff001fecfa = t418;
    *(uint8_t*)0x7fff001fecf9 = t419;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x1410e7838: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t420;
    *(uint8_t*)0x7fff001fed96 = t421;
    *(uint8_t*)0x7fff001fed95 = t422;
    *(uint8_t*)0x7fff001fed94 = t423;
    *(uint8_t*)0x7fff001fed93 = t424;
    *(uint8_t*)0x7fff001fed92 = t425;
    *(uint8_t*)0x7fff001fed91 = t426;
    *(uint64_t*)0x7fff001fed90 = v3130;

    // 0x1410e7847: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v3143;

    // 0x1410e785b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3158;

    // 0x1410e7867: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t434;
    *(uint8_t*)0x7fff001fed7e = t435;
    *(uint8_t*)0x7fff001fed7d = t436;
    *(uint8_t*)0x7fff001fed7c = t437;
    *(uint8_t*)0x7fff001fed7b = t438;
    *(uint8_t*)0x7fff001fed7a = t439;
    *(uint8_t*)0x7fff001fed79 = t440;
    *(uint64_t*)0x7fff001fed78 = v3171;

    // 0x1410e7876: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3184;

    // 0x1410e7882: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t441;
    *(uint8_t*)0x7fff001fed5e = t442;
    *(uint8_t*)0x7fff001fed5d = t443;
    *(uint8_t*)0x7fff001fed5c = t444;
    *(uint8_t*)0x7fff001fed5b = t445;
    *(uint8_t*)0x7fff001fed5a = t446;
    *(uint8_t*)0x7fff001fed59 = t447;
    *(uint64_t*)0x7fff001fed58 = v3197;

    // 0x1410e7891: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t448;
    *(uint8_t*)0x7fff001fed06 = t449;
    *(uint8_t*)0x7fff001fed05 = t450;
    *(uint8_t*)0x7fff001fed04 = t451;
    *(uint8_t*)0x7fff001fed03 = t452;
    *(uint8_t*)0x7fff001fed02 = t453;
    *(uint8_t*)0x7fff001fed01 = t454;
    *(uint64_t*)0x7fff001fed00 = v3210;

    // 0x1410e78a0: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t455;
    *(uint8_t*)0x7fff001fecbe = t456;
    *(uint8_t*)0x7fff001fecbd = t457;
    *(uint8_t*)0x7fff001fecbc = t458;
    *(uint8_t*)0x7fff001fecbb = t459;
    *(uint8_t*)0x7fff001fecba = t460;
    *(uint8_t*)0x7fff001fecb9 = t461;
    *(uint64_t*)0x7fff001fecb8 = v3223;

    // 0x1410e78af: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t462;
    *(uint8_t*)0x7fff001fee0e = t463;
    *(uint8_t*)0x7fff001fee0d = t464;
    *(uint8_t*)0x7fff001fee0c = t465;
    *(uint8_t*)0x7fff001fee0b = t466;
    *(uint8_t*)0x7fff001fee0a = t467;
    *(uint8_t*)0x7fff001fee09 = t468;
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x1410e78bb: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t469;
    *(uint8_t*)0x7fff001fecee = t470;
    *(uint8_t*)0x7fff001feced = t471;
    *(uint8_t*)0x7fff001fecec = t472;
    *(uint8_t*)0x7fff001feceb = t473;
    *(uint8_t*)0x7fff001fecea = t474;
    *(uint8_t*)0x7fff001fece9 = t475;
    *(uint64_t*)0x7fff001fece8 = v3249;

    // 0x1410e78c2: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1410e78db: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3282;

    // 0x1410e78f6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v3280;

    // 0x1410e790b: cmp esi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x8;

    // 0x1410e791f: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e799e: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x699808c6c3aa1718;

    // 0x1410e79a8: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3542;

    // 0x1410e79d0: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3588;

    // 0x1410e79df: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3609;

    // 0x1410e79ed: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3636;

    // 0x1410e7a07: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1410e7a27: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e7a4b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3749;

    // 0x1410e7a61: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3781;

    // 0x1410e7a6f: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x11;

    // 0x1410e7a83: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e7a9a: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3880;

    // 0x1410e7aab: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3908;

    // 0x1410e7ab4: add ecx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t476;

    // 0x1410e7abd: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = t477;
    *(uint8_t*)0x7fff001fed6a = t478;
    *(uint8_t*)0x7fff001fed69 = t479;
    *(uint32_t*)0x7fff001fed68 = t480;

    // 0x1410e7aca: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v3651;

    // 0x1410e7ad6: cmp r9d, 0x12
    *(bytes<0>*)<sym> = 0x400;

    // 0x1410e7ae1: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x18;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2825;

    // 0x1410e7af4: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x1410e7b0d: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v4069;

    // 0x1410e7b22: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4099;

    // 0x1410e7b37: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x5d8573e7;

    // 0x1410e7b44: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x14;

    // 0x1410e7b58: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e7b6f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4228;

    // 0x1410e7b87: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4266;

    // 0x1410e7c45: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1410e7c84: mov dword ptr [rbp - 0x160], ebx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1410e7c8f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4568;

    // 0x1410e7cd2: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4646;

    // 0x1410e7d67: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4693;

    // 0x1410e7dd0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x29;
    *(uint8_t*)0x7fff001fed86 = 0x2f;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x79;
    *(uint8_t*)0x7fff001fed83 = 0xa2;
    *(uint8_t*)0x7fff001fed82 = 0x7a;
    *(uint8_t*)0x7fff001fed81 = 0xe9;
    *(uint64_t*)0x7fff001fed80 = v3464;

    // 0x1410e7e42: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x9b;
    *(uint8_t*)0x7fff001fec56 = 0xd1;
    *(uint8_t*)0x7fff001fec55 = 0xa5;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x8e;
    *(uint8_t*)0x7fff001fec52 = 0xda;
    *(uint8_t*)0x7fff001fec51 = 0xd0;
    *(uint64_t*)0x7fff001fec50 = v5072;

    // 0x1410e7e68: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = t481;
    *(uint8_t*)0x7fff001fec96 = t482;
    *(uint8_t*)0x7fff001fec95 = t483;
    *(uint8_t*)0x7fff001fec94 = t484;
    *(uint8_t*)0x7fff001fec93 = t485;
    *(uint8_t*)0x7fff001fec92 = t486;
    *(uint8_t*)0x7fff001fec91 = t487;
    *(uint64_t*)0x7fff001fec90 = v5122;

    // 0x1410e7e76: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5097;

    // 0x1410e7e80: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t488;
    *(uint8_t*)0x7fff001fec8e = t489;
    *(uint8_t*)0x7fff001fec8d = t490;
    *(uint8_t*)0x7fff001fec8c = t491;
    *(uint8_t*)0x7fff001fec8b = t492;
    *(uint8_t*)0x7fff001fec8a = t493;
    *(uint8_t*)0x7fff001fec89 = t494;
    *(uint64_t*)0x7fff001fec88 = v5108;

    // 0x1410e7e8b: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5178;

    // 0x1410e7ea4: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5208;

    // 0x1410e7ec3: lea ecx, [r10 + rsi]
    *(bytes<0>*)<sym> = t495;

    // 0x1410e7edc: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5284;

    // 0x1410e7eff: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5336;

    // 0x1410e7f0e: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v5365;

    // 0x1410e7f1d: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5382;

    // 0x1410e7f2b: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v5409;

    // 0x1410e7f38: mov r12d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1410e7f3b: and r12d, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x1410e7f3e: and r13d, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x1410e7f44: and edx, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x1410e7f52: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t499;

    // 0x1410e7f56: and r14d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1410e7f59: cmp r12d, r13d
    *(bytes<0>*)<sym> = t501;

    // 0x1410e7f68: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e7f6f: mov dword ptr [rbp - 8], r15d
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1410e7f73: add ecx, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1410e7f88: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t503;
    *(uint8_t*)0x7fff001fec86 = t504;
    *(uint8_t*)0x7fff001fec85 = t505;
    *(uint8_t*)0x7fff001fec84 = t506;
    *(uint8_t*)0x7fff001fec83 = t507;
    *(uint8_t*)0x7fff001fec82 = t508;
    *(uint8_t*)0x7fff001fec81 = t509;
    *(uint64_t*)0x7fff001fec80 = v5556;

    // 0x1410e7f8f: and r13d, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1410e7f92: and r15d, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1410e7f95: mov dword ptr [rbp - 0x154], r15d
    *(uint8_t*)0x7fff001fecdf = t511;
    *(uint8_t*)0x7fff001fecde = t512;
    *(uint8_t*)0x7fff001fecdd = t513;
    *(uint8_t*)0x7fff001fecdc = t514;
    *(uint32_t*)0x7fff001fecdc = v5582;

    // 0x1410e7fa3: mov ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1410e7fa5: and ecx, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x1410e7fa8: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = t517;
    *(uint8_t*)0x7fff001fede6 = t518;
    *(uint8_t*)0x7fff001fede5 = t519;
    *(uint8_t*)0x7fff001fede4 = t520;
    *(uint32_t*)0x7fff001fede4 = v5609;

    // 0x1410e7fae: cmp r14d, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x1410e7fb5: mov dword ptr [rbp - 0x15c], r15d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = t522;
    *(uint32_t*)0x7fff001fecd4 = t523;

    // 0x1410e7fd1: mov qword ptr [r12 + r14], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5648;

    // 0x1410e7fd5: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = t524;
    *(uint32_t*)0x7fff001fecd8 = t525;

    // 0x1410e7fdb: add eax, esi
    *(bytes<0>*)<sym> = t525;

    // 0x1410e7fdf: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t526;

    // 0x1410e7fe7: mov edi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1410e7fe9: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = t527;

    // 0x1410e8015: and edi, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1410e8017: or edi, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x1410e8039: cmp qword ptr [rbp - 0x1b8], r14
    *(bytes<0>*)<sym> = v5178;

    // 0x1410e804e: cmp r9, r14
    *(bytes<0>*)<sym> = v5302;

    // 0x1410e8076: add edx, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x1410e8079: add edx, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1410e807d: and ecx, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x1410e8083: cmp dword ptr [rbp - 0x154], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e80af: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e80d7: and r11d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1410e80ef: xor edx, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x1410e80ff: cmp dword ptr [rbp - 0x4c], ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1410e8110: mov r12d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t480;

    // 0x1410e811c: mov esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t527;

    // 0x1410e8129: mov r12d, dword ptr [rbp - 0x15c]
    *(bytes<0>*)<sym> = t523;

    // 0x1410e8136: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t535;

    // 0x1410e814a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e8165: mov word ptr [rdi + rdx], r9w
    *(uint8_t*)0x7fff001fedc1 = 0x73;
    *(uint16_t*)0x7fff001fedc0 = 0x73e7;

    // 0x1410e8170: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e8180: movzx eax, al
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x1410e81b7: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t538;
    *(uint8_t*)0x7fff001fed3e = t539;
    *(uint8_t*)0x7fff001fed3d = t540;
    *(uint8_t*)0x7fff001fed3c = t541;
    *(uint8_t*)0x7fff001fed3b = t542;
    *(uint8_t*)0x7fff001fed3a = t543;
    *(uint8_t*)0x7fff001fed39 = t544;
    *(uint64_t*)0x7fff001fed38 = v6266;

    // 0x1410e8227: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t545;
    *(uint8_t*)0x7fff001fed36 = t546;
    *(uint8_t*)0x7fff001fed35 = t547;
    *(uint8_t*)0x7fff001fed34 = t548;
    *(uint8_t*)0x7fff001fed33 = t549;
    *(uint8_t*)0x7fff001fed32 = t550;
    *(uint8_t*)0x7fff001fed31 = t551;
    *(uint64_t*)0x7fff001fed30 = v6416;

    // 0x1410e8306: cmp r8, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x1410e8318: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6678;

    // 0x1410e8325: and esi, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1410e8334: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t554;
    *(uint8_t*)0x7fff001fed2e = t555;
    *(uint8_t*)0x7fff001fed2d = t556;
    *(uint8_t*)0x7fff001fed2c = t557;
    *(uint8_t*)0x7fff001fed2b = t558;
    *(uint8_t*)0x7fff001fed2a = t559;
    *(uint8_t*)0x7fff001fed29 = t560;
    *(uint64_t*)0x7fff001fed28 = v6707;

    // 0x1410e8345: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t561;
    *(uint8_t*)0x7fff001fecee = t562;
    *(uint8_t*)0x7fff001feced = t563;
    *(uint8_t*)0x7fff001fecec = t564;
    *(uint8_t*)0x7fff001feceb = t565;
    *(uint8_t*)0x7fff001fecea = t566;
    *(uint8_t*)0x7fff001fece9 = t567;
    *(uint64_t*)0x7fff001fece8 = v6728;

    // 0x1410e8353: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t568;
    *(uint8_t*)0x7fff001fed16 = t569;
    *(uint8_t*)0x7fff001fed15 = t570;
    *(uint8_t*)0x7fff001fed14 = t571;
    *(uint8_t*)0x7fff001fed13 = t572;
    *(uint8_t*)0x7fff001fed12 = t573;
    *(uint8_t*)0x7fff001fed11 = t574;
    *(uint64_t*)0x7fff001fed10 = v6749;

    // 0x1410e835d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t575;
    *(uint8_t*)0x7fff001fed8e = t576;
    *(uint8_t*)0x7fff001fed8d = t577;
    *(uint8_t*)0x7fff001fed8c = t578;
    *(uint8_t*)0x7fff001fed8b = t579;
    *(uint8_t*)0x7fff001fed8a = t580;
    *(uint8_t*)0x7fff001fed89 = t581;
    *(uint64_t*)0x7fff001fed88 = v6696;

    // 0x1410e83a1: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t582;
    *(uint8_t*)0x7fff001fed1e = t583;
    *(uint8_t*)0x7fff001fed1d = t584;
    *(uint8_t*)0x7fff001fed1c = t585;
    *(uint8_t*)0x7fff001fed1b = t586;
    *(uint8_t*)0x7fff001fed1a = t587;
    *(uint8_t*)0x7fff001fed19 = t588;
    *(uint64_t*)0x7fff001fed18 = v6833;

    // 0x1410e83d2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6890;

    // 0x1410e849f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7123;

    // 0x1410e8502: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x63f46842c63cbbc;

    // 0x1410e8516: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7253;

    // 0x1410e8549: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x26;
    *(uint8_t*)0x7fff001fed26 = 0xb6;
    *(uint8_t*)0x7fff001fed25 = 0xe1;
    *(uint8_t*)0x7fff001fed24 = 0xa7;
    *(uint8_t*)0x7fff001fed23 = 0xd7;
    *(uint8_t*)0x7fff001fed22 = 0x2e;
    *(uint8_t*)0x7fff001fed21 = 0x94;
    *(uint64_t*)0x7fff001fed20 = v7324;

    // 0x1410e866c: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v7362;

    // 0x1410e8674: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7667;

    // 0x1410e867b: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7639;

    // 0x1410e867f: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v7352;

    // 0x1410e869d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7730;

    // 0x1410e86dc: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7805;

    // 0x1410e86ed: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0x59;
    *(uint8_t*)0x7fff001fedad = 0xfb;
    *(uint8_t*)0x7fff001fedac = 0x65;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0x95;
    *(uint8_t*)0x7fff001feda9 = 0x74;
    *(uint64_t*)0x7fff001feda8 = v7834;

    // 0x1410e8718: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7900;

    // 0x1410e881b: mov byte ptr [rbp - 0x4c], bl
    *(uint8_t*)0x7fff001fede4 = 0xee;

    // 0x1410e882a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8216;

    // 0x1410e886b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa2;
    *(uint8_t*)0x7fff001fed46 = 0x7;
    *(uint8_t*)0x7fff001fed45 = 0x83;
    *(uint8_t*)0x7fff001fed44 = 0xf3;
    *(uint8_t*)0x7fff001fed43 = 0x2;
    *(uint8_t*)0x7fff001fed42 = 0x7;
    *(uint8_t*)0x7fff001fed41 = 0x23;
    *(uint64_t*)0x7fff001fed40 = v8298;

    // 0x1410e8945: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8563;

    // 0x1410e898f: cmp r13, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x1410e89ce: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t597;
    *(uint8_t*)0x7fff001fed4e = t598;
    *(uint8_t*)0x7fff001fed4d = t599;
    *(uint8_t*)0x7fff001fed4c = t600;
    *(uint8_t*)0x7fff001fed4b = t601;
    *(uint8_t*)0x7fff001fed4a = t602;
    *(uint8_t*)0x7fff001fed49 = t603;
    *(uint64_t*)0x7fff001fed48 = v8731;

    // 0x1410e8a1c: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8675;

    // 0x1410e8a33: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t604;
    *(uint8_t*)0x7fff001fee0e = t605;
    *(uint8_t*)0x7fff001fee0d = t606;
    *(uint8_t*)0x7fff001fee0c = t607;
    *(uint8_t*)0x7fff001fee0b = t608;
    *(uint8_t*)0x7fff001fee0a = t609;
    *(uint8_t*)0x7fff001fee09 = t610;
    *(uint64_t*)0x7fff001fee08 = v8886;

    // 0x1410e8abc: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9060;

    // 0x1410e8b08: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9166;

    // 0x1410e8b19: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9186;

    // 0x1410e8b2a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9206;

    // 0x1410e8b31: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v9230;

    // 0x1410e8b62: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9288;

    // 0x1410e8b78: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t618;
    *(uint8_t*)0x7fff001fecf6 = t619;
    *(uint8_t*)0x7fff001fecf5 = t620;
    *(uint8_t*)0x7fff001fecf4 = t621;
    *(uint8_t*)0x7fff001fecf3 = t622;
    *(uint8_t*)0x7fff001fecf2 = t623;
    *(uint8_t*)0x7fff001fecf1 = t624;
    *(uint64_t*)0x7fff001fecf0 = v9333;

    // 0x1410e8b88: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9354;

    // 0x1410e8bd8: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t625;
    *(uint8_t*)0x7fff001fecfe = t626;
    *(uint8_t*)0x7fff001fecfd = t627;
    *(uint8_t*)0x7fff001fecfc = t628;
    *(uint8_t*)0x7fff001fecfb = t629;
    *(uint8_t*)0x7fff001fecfa = t630;
    *(uint8_t*)0x7fff001fecf9 = t631;
    *(uint64_t*)0x7fff001fecf8 = v9438;

    // 0x1410e8c1e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9503;

    // 0x1410e8c64: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v9589;

    // 0x1410e8c75: or eax, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x1410e8c78: lea r15d, [r11 + r13]
    *(bytes<0>*)<sym> = t633;

    // 0x1410e8c7f: sub r15d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x1410e8c8c: and ecx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1410e8c8e: and r15d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1410e8caa: or eax, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x1410e8cb0: cmp edx, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x1410e8cb8: cmp r15d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1410e8cbe: lea ecx, [r9 + r13]
    *(bytes<0>*)<sym> = t637;

    // 0x1410e8cc2: add ecx, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x1410e8cc8: sub ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x1410e8cca: sub ecx, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x1410e8cd5: and r14d, edi
    *(bytes<0>*)<sym> = t643;

    // 0x1410e8cd8: and esi, edi
    *(bytes<0>*)<sym> = t644;

    // 0x1410e8ce8: or edi, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x1410e8ced: cmp r11d, r14d
    *(bytes<0>*)<sym> = t646;

    // 0x1410e8cf3: add r9d, r10d
    *(bytes<0>*)<sym> = t647;

    // 0x1410e8cf9: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t648;

    // 0x1410e8d04: and r11d, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x1410e8d07: or r11d, ecx
    *(bytes<0>*)<sym> = t650;

    // 0x1410e8d0c: cmp esi, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x1410e8d12: add eax, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x1410e8d14: neg eax
    *(bytes<0>*)<sym> = t653;

    // 0x1410e8d18: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t654;

    // 0x1410e8d21: and esi, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x1410e8d23: or esi, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x1410e8d25: add esi, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1410e8d27: add r8d, edx
    *(bytes<0>*)<sym> = t645;

    // 0x1410e8d2a: add r8d, r11d
    *(bytes<0>*)<sym> = t658;

    // 0x1410e8d2d: sub r8d, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1410e8d50: lea eax, [rcx + r12]
    *(bytes<0>*)<sym> = t660;

    // 0x1410e8d54: or ecx, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x1410e8d5c: sub eax, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1410e8d68: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t663;
    *(uint8_t*)0x7fff001fed7e = t664;
    *(uint8_t*)0x7fff001fed7d = t665;
    *(uint8_t*)0x7fff001fed7c = t666;
    *(uint8_t*)0x7fff001fed7b = t667;
    *(uint8_t*)0x7fff001fed7a = t668;
    *(uint8_t*)0x7fff001fed79 = t669;
    *(uint64_t*)0x7fff001fed78 = v10047;

    // 0x1410e8d77: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v10068;

    // 0x1410e8d7b: mov esi, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1410e8d83: and esi, edi
    *(bytes<0>*)<sym> = t678;

    // 0x1410e8d85: and ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x1410e8d87: and eax, edi
    *(bytes<0>*)<sym> = t680;

    // 0x1410e8d90: mov r10d, r8d
    *(bytes<0>*)<sym> = t681;

    // 0x1410e8d93: and r10d, edi
    *(bytes<0>*)<sym> = t682;

    // 0x1410e8d96: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t681;

    // 0x1410e8d9a: or r8d, r13d
    *(bytes<0>*)<sym> = t681;

    // 0x1410e8da0: cmp esi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1410e8da8: cmp eax, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x1410e8dad: add edi, r9d
    *(bytes<0>*)<sym> = t685;

    // 0x1410e8db3: sub edi, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x1410e8db6: sub edi, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x1410e8dc7: and r11d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x1410e8dca: and r14d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1410e8dd3: or ecx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x1410e8dd8: cmp r10d, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x1410e8ddf: add r13d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x1410e8de4: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = t693;

    // 0x1410e8def: and esi, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1410e8df2: or esi, edi
    *(bytes<0>*)<sym> = t695;

    // 0x1410e8df6: cmp r14d, r11d
    *(bytes<0>*)<sym> = t696;

    // 0x1410e8dfd: add r8d, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1410e8e00: neg r8d
    *(bytes<0>*)<sym> = t698;

    // 0x1410e8e06: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t699;

    // 0x1410e8e11: and r9d, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x1410e8e14: or r9d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x1410e8e17: add r9d, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x1410e8e1a: add edx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x1410e8e1d: add edx, esi
    *(bytes<0>*)<sym> = t703;

    // 0x1410e8e1f: sub edx, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1410e8e64: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t705;
    *(uint8_t*)0x7fff001fed7e = t706;
    *(uint8_t*)0x7fff001fed7d = t707;
    *(uint8_t*)0x7fff001fed7c = t708;
    *(uint8_t*)0x7fff001fed7b = t709;
    *(uint8_t*)0x7fff001fed7a = t710;
    *(uint8_t*)0x7fff001fed79 = t711;
    *(uint64_t*)0x7fff001fed78 = v10495;

    // 0x1410e8f30: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t712;
    *(uint8_t*)0x7fff001fedd6 = t713;
    *(uint8_t*)0x7fff001fedd5 = t714;
    *(uint8_t*)0x7fff001fedd4 = t715;
    *(uint8_t*)0x7fff001fedd3 = t716;
    *(uint8_t*)0x7fff001fedd2 = t717;
    *(uint8_t*)0x7fff001fedd1 = t718;
    *(uint64_t*)0x7fff001fedd0 = v10701;

    // 0x1410e8f4b: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t719;
    *(uint8_t*)0x7fff001fedde = t720;
    *(uint8_t*)0x7fff001feddd = t721;
    *(uint8_t*)0x7fff001feddc = t722;
    *(uint8_t*)0x7fff001feddb = t723;
    *(uint8_t*)0x7fff001fedda = t724;
    *(uint8_t*)0x7fff001fedd9 = t725;
    *(uint64_t*)0x7fff001fedd8 = v10742;

    // 0x1410e8f69: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x39;
    *(uint8_t*)0x7fff001fee2a = 0xac;
    *(uint8_t*)0x7fff001fee29 = 0x90;
    *(uint64_t*)0x7fff001fee28 = v10784;

    // 0x1410e8faf: cmp dword ptr [rbp - 0xc], eax
    *(bytes<0>*)<sym> = 0xfe536be6;

    // 0x1410e8fb8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1410e9002: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x50;

    // 0x1410e9007: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfff194dc;

    // 0x1410e900d: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x1410e9015: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3dc3;

    // 0x1410e9036: cmp dword ptr [rbp - 0xbc], r11d
    *(bytes<0>*)<sym> = 0xfe5cbbf2;

    // 0x1410e9045: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1a3440e;

    // 0x1410e9055: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e9073: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x7fff001ff00f = t726;
    *(uint8_t*)0x7fff001ff00e = t727;
    *(uint8_t*)0x7fff001ff00d = t728;
    *(uint8_t*)0x7fff001ff00c = t729;
    *(uint8_t*)0x7fff001ff00b = t730;
    *(uint8_t*)0x7fff001ff00a = t731;
    *(uint8_t*)0x7fff001ff009 = t732;
    *(uint64_t*)0x7fff001ff008 = v11209;

    // 0x1410e907e: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e90d6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410e90e0: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0xfc7c912f;

    // 0x1410e90ee: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t733;
    *(uint8_t*)0x7fff001fee46 = t734;
    *(uint8_t*)0x7fff001fee45 = t735;
    *(uint8_t*)0x7fff001fee44 = t736;
    *(uint8_t*)0x7fff001fee43 = t737;
    *(uint8_t*)0x7fff001fee42 = t738;
    *(uint8_t*)0x7fff001fee41 = t739;
    *(uint64_t*)0x7fff001fee40 = v11433;

    // 0x1410e90f5: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t740;
    *(uint8_t*)0x7fff001fee4e = t741;
    *(uint8_t*)0x7fff001fee4d = t742;
    *(uint8_t*)0x7fff001fee4c = t743;
    *(uint8_t*)0x7fff001fee4b = t744;
    *(uint8_t*)0x7fff001fee4a = t745;
    *(uint8_t*)0x7fff001fee49 = t746;
    *(uint64_t*)0x7fff001fee48 = v11446;

    // 0x1410e9100: mov qword ptr [r8 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t747;
    *(uint8_t*)0x7fff001fee76 = t748;
    *(uint8_t*)0x7fff001fee75 = t749;
    *(uint8_t*)0x7fff001fee74 = t750;
    *(uint8_t*)0x7fff001fee73 = t751;
    *(uint8_t*)0x7fff001fee72 = t752;
    *(uint8_t*)0x7fff001fee71 = t753;
    *(uint64_t*)0x7fff001fee70 = v11459;

    // 0x1410e910b: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t754;
    *(uint8_t*)0x7fff001feece = t755;
    *(uint8_t*)0x7fff001feecd = t756;
    *(uint8_t*)0x7fff001feecc = t757;
    *(uint8_t*)0x7fff001feecb = t758;
    *(uint8_t*)0x7fff001feeca = t759;
    *(uint8_t*)0x7fff001feec9 = t760;
    *(uint64_t*)0x7fff001feec8 = v11472;

    // 0x1410e9119: mov qword ptr [r8 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11485;

    // 0x1410e9127: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t761;
    *(uint8_t*)0x7fff001fef2e = t762;
    *(uint8_t*)0x7fff001fef2d = t763;
    *(uint8_t*)0x7fff001fef2c = t764;
    *(uint8_t*)0x7fff001fef2b = t765;
    *(uint8_t*)0x7fff001fef2a = t766;
    *(uint8_t*)0x7fff001fef29 = t767;
    *(uint64_t*)0x7fff001fef28 = v11498;

    // 0x1410e9132: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t768;
    *(uint8_t*)0x7fff001fef36 = t769;
    *(uint8_t*)0x7fff001fef35 = t770;
    *(uint8_t*)0x7fff001fef34 = t771;
    *(uint8_t*)0x7fff001fef33 = t772;
    *(uint8_t*)0x7fff001fef32 = t773;
    *(uint8_t*)0x7fff001fef31 = t774;
    *(uint64_t*)0x7fff001fef30 = v11511;

    // 0x1410e913d: mov qword ptr [r8 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t775;
    *(uint8_t*)0x7fff001fef3e = t776;
    *(uint8_t*)0x7fff001fef3d = t777;
    *(uint8_t*)0x7fff001fef3c = t778;
    *(uint8_t*)0x7fff001fef3b = t779;
    *(uint8_t*)0x7fff001fef3a = t780;
    *(uint8_t*)0x7fff001fef39 = t781;
    *(uint64_t*)0x7fff001fef38 = v11524;

    // 0x1410e914f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3836ed1;

    // 0x1410e9246: xor r9d, r11d
    *(bytes<0>*)<sym> = t782;

    // 0x1410e9249: imul r8d, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x1410e924d: xor r14d, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x1410e9250: imul r10d, r14d
    *(bytes<0>*)<sym> = t785;

    // 0x1410e9254: xor r10d, r8d
    *(bytes<0>*)<sym> = t786;

    // 0x1410e9269: movzx r8d, r10b
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x1410e92a2: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t789;
    *(uint8_t*)0x7fff001fef96 = t790;
    *(uint8_t*)0x7fff001fef95 = t791;
    *(uint8_t*)0x7fff001fef94 = t792;
    *(uint8_t*)0x7fff001fef93 = t793;
    *(uint8_t*)0x7fff001fef92 = t794;
    *(uint8_t*)0x7fff001fef91 = t795;
    *(uint64_t*)0x7fff001fef90 = v11959;

    // 0x1410e9302: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t796;
    *(uint8_t*)0x7fff001fefb6 = t797;
    *(uint8_t*)0x7fff001fefb5 = t798;
    *(uint8_t*)0x7fff001fefb4 = t799;
    *(uint8_t*)0x7fff001fefb3 = t800;
    *(uint8_t*)0x7fff001fefb2 = t801;
    *(uint8_t*)0x7fff001fefb1 = t802;
    *(uint64_t*)0x7fff001fefb0 = v12090;

    // 0x1410e93bf: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xde;
    *(uint8_t*)0x7fff001fefde = 0x42;
    *(uint8_t*)0x7fff001fefdd = 0x96;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x55;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0xfb;
    *(uint64_t*)0x7fff001fefd8 = v12285;

    // 0x1410e93db: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd2;
    *(uint8_t*)0x7fff001fefe6 = 0x5f;
    *(uint8_t*)0x7fff001fefe5 = 0xe4;
    *(uint8_t*)0x7fff001fefe4 = 0x16;
    *(uint8_t*)0x7fff001fefe3 = 0xdc;
    *(uint8_t*)0x7fff001fefe2 = 0x20;
    *(uint8_t*)0x7fff001fefe1 = 0x6;
    *(uint64_t*)0x7fff001fefe0 = v12314;

    // 0x140399e50: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140399e55;

    // 0x140399e5d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140399e61;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;
```
