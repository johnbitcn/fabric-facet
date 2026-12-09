package com.facet.client;

import java.util.Map;
import java.util.function.Predicate;

import net.fabricmc.fabric.api.client.renderer.v1.mesh.QuadEmitter;
import net.fabricmc.fabric.api.client.renderer.v1.model.FabricBlockStateModel;
import net.minecraft.client.renderer.block.BlockAndTintGetter;
import net.minecraft.client.renderer.block.dispatch.BlockStateModel;
import net.minecraft.client.renderer.rendertype.RenderTypes;
import net.minecraft.client.renderer.texture.SpriteLoader;
import net.minecraft.client.resources.model.ModelManager;
import net.minecraft.client.resources.model.sprite.MaterialBaker;
import net.minecraft.core.BlockPos;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.block.state.BlockState;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertSame;

final class FacetRenderHooksTest {
	@Test
	void hologramLinesUseTheOitCompatibleType() {
		assertSame(RenderTypes.linesTranslucentNoDepthWrite(),
				FacetMcBridge.oitSurfaceRenderType(RenderTypes.linesTranslucent()));
		assertSame(RenderTypes.translucentMovingBlock(),
				FacetMcBridge.oitSurfaceRenderType(RenderTypes.translucentMovingBlock()));
	}

	@Test
	void modelBakeMixinTargetsMatchVanillaClasses() throws ReflectiveOperationException {
		assertEquals(SpriteLoader.Preparations.class,
				MaterialBaker.class.getDeclaredField("blockAtlas").getType());
		assertEquals(void.class,
				MaterialBaker.class.getDeclaredMethod("logMissingTextures").getReturnType());

		assertEquals(Map.class,
				ModelManager.class.getDeclaredMethod("createBlockStateToModelDispatch",
						Map.class, BlockStateModel.class).getReturnType());
	}

	@Test
	void outlineModelOverridesFabricQuadEmission() throws ReflectiveOperationException {
		Class<?> model = Class.forName("com.facet.client.FacetBlockOverlay$OutlineBlockStateModel");
		var hook = FabricBlockStateModel.class.getMethod("emitQuads", QuadEmitter.class,
				BlockAndTintGetter.class, BlockPos.class, BlockState.class, RandomSource.class, Predicate.class);
		assertEquals(hook.getReturnType(), model.getDeclaredMethod(hook.getName(), hook.getParameterTypes()).getReturnType());
	}
}
