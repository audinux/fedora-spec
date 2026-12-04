# Status: experimental (first unbundling pass, needs COPR build validation)
# Tag: Audio, MIDI, Sequencer, Tracker
# Type: Standalone
# Category: Audio, Sequencer

# Radium's upstream Linux build (make packages && ./build_linux.sh) compiles
# several vendored third-party sources from source tarballs shipped in the
# git tree. Two of them cannot reasonably be unbundled for this package:
#
#  - Python 2.7.18: Radium's C API usage (common/includepython.h) hard-rejects
#    any Python other than 2.7, and parts of the UI are implemented as
#    embedded Python 2 scripts. Python 2 was fully retired from Fedora
#    (see https://fedoraproject.org/wiki/Changes/RetirePython2.7), so there
#    is no system Python 2.7 to link against. Porting this to Python 3 is an
#    upstream-level effort, out of scope here.
#  - Faust (with its LLVM backend): used to generate Radium's built-in DSP
#    code at build time, not just the optional FaustDev feature. Left
#    vendored for this first pass.
#
# The following are unbundled in favor of Fedora system packages:
#  - libxcb/xcb-proto: RADIUM_BUILD_LIBXCB=0 already uses the system libxcb
#    (upstream-provided switch, see bin/packages/build.sh).
#  - libpd / old libpds / Pd externals / the bundled antialiased Tcl/Tk wish:
#    these are only needed for the optional Pd/Pd2 tracker-scripting
#    features (INCLUDE_PDDEV / INCLUDE_PD2DEV). Fedora does not package
#    libpd, and Radium carries deep custom patches against it, so instead
#    of vendoring it the Pd/Pd2 features are disabled for this package
#    (radium-skip-libpd-bundling.patch makes bin/packages/build.sh actually
#    honor those toggles, since upstream's own script currently builds
#    libpd/libpds unconditionally regardless of them).
#
# Still bundled for this first pass (candidates for a follow-up iteration):
# Boehm GC, FluidSynth 1.1.6 and QScintilla. Fedora ships compatible-looking
# packages for all three (gc-devel, fluidsynth-devel, qscintilla-qt6-devel),
# but Radium's own code has confirmed source-level incompatibilities with
# the modern system versions (e.g. a Radium-only GC guard symbol, and
# FluidSynth 1.x vs 2.x FLUID_OK/error-code semantics), so swapping them in
# needs real source patches that should be validated with an actual build
# first.

%global vstsdk_dir VST_SDK/VST2_SDK

Name: radium
Version: 8.4.55
Release: 1%{?dist}
Summary: A graphical music editor - a next generation tracker
# COPYING ships plain GPLv2, but current source file headers say "or later".
License: GPL-2.0-or-later
URL: https://github.com/kmatheussen/radium
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/kmatheussen/%{name}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

# The VST2 SDK is required to compile Radium's (and JUCE's) VST2 plugin
# hosting support. Steinberg withdrew the public download for the VST 2.4
# headers; this is a mirror of the last publicly archived VST SDK release
# recovered from the Wayback Machine
# (https://web.archive.org/web/20181016150224/https://download.steinberg.net/sdk_downloads/vstsdk3610_11_06_2018_build_37.zip),
# re-hosted by the packager, who has a signed agreement with Steinberg
# covering its use.
Source1: http://ycollette.free.fr/LMMS/vstsdk3610_11_06_2018_build_37.zip

# Upstream's bin/packages/build.sh unconditionally builds libpd, the old
# libpds tree and the Pd externals regardless of INCLUDE_PDDEV/INCLUDE_PD2DEV.
# This patch makes it honor those toggles so disabling the Pd/Pd2 features
# (see %%build) actually skips building/bundling libpd and the antialiased
# Tcl/Tk wish instead of just hiding them from the final link.
Patch0: radium-skip-libpd-bundling.patch

BuildRequires: gcc gcc-c++
BuildRequires: make
BuildRequires: git
BuildRequires: unzip
BuildRequires: pkgconfig
BuildRequires: qt6-rpm-macros
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtsvg-devel
BuildRequires: qt6-qt5compat-devel
BuildRequires: qt6-qttools-devel
BuildRequires: qt6-qtshadertools-devel
BuildRequires: alsa-lib-devel
BuildRequires: pkgconfig(jack)
BuildRequires: libsndfile-devel
BuildRequires: libsamplerate-devel
BuildRequires: liblo-devel
BuildRequires: liblrdf-devel
BuildRequires: glib2-devel
BuildRequires: freetype-devel
BuildRequires: libX11-devel
BuildRequires: libXext-devel
BuildRequires: libxcb-devel
BuildRequires: libxkbcommon-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: binutils-devel
BuildRequires: guile22-devel
BuildRequires: boost-devel
BuildRequires: llvm-devel
BuildRequires: mesa-libGL-devel
BuildRequires: desktop-file-utils

Requires: hicolor-icon-theme

%description
Radium is a free (as in speech) music editor with a novel interface.
It's inspired by trackers, but has fewer limitations and uses graphics
to show musical data.

%prep
%autosetup -p1 -n %{name}-%{version}
unzip -q %{SOURCE1} -d %{_builddir}

%build
export BUILDTYPE=RELEASE
export FULL_VERSION=1
# Disable the Pd/Pd2 tracker-scripting features: this avoids needing to
# bundle or unbundle libpd and the patched antialiased Tcl/Tk wish (see the
# comment at the top of this file).
export INCLUDE_PDDEV=0
export INCLUDE_PD2DEV=0
# Use the system libxcb/xcb-proto instead of building them from the
# vendored tarballs (existing upstream switch).
export RADIUM_BUILD_LIBXCB=0
export RADIUM_VST2SDK_PATH=%{_builddir}/%{vstsdk_dir}

export PATH=%{_qt6_bindir}:$PATH
export QMAKE=%{_qt6_bindir}/qmake6
export MOC=%{_qt6_bindir}/moc
export UIC=%{_qt6_bindir}/uic
export QSB=%{_qt6_bindir}/qsb

mkdir -p bin-rpm
cp /usr/bin/guile2.2 bin-rpm/guile
export PATH=`pwd`/bin-rpm:$PATH
export PATH=/usr/lib64/qt6/libexec/:$PATH
export QT_HOST_LIBEXECS=/usr/lib64/qt6/libexec

make packages UIC=/usr/lib64/qt6/libexec/uic MOC=/usr/lib64/qt6/libexec/moc
./build_linux.sh -j%{_smp_build_ncpus} 

%install

# install.sh decides what to install by running "git ls-files" against a
# git checkout; since we're building from a release tarball, give it a
# throwaway git index to read instead of patching its file-selection logic.
git init -q
git add -A

./install.sh %{buildroot}%{_libexecdir}

install -d %{buildroot}%{_bindir}
ln -s %{_libexecdir}/%{name}/radium %{buildroot}%{_bindir}/%{name}

install -d %{buildroot}%{_datadir}/applications
desktop-file-install --dir=%{buildroot}%{_datadir}/applications bin/radium.desktop

install -d %{buildroot}%{_datadir}/mime/packages
install -m 644 bin/radium-mimetype.xml %{buildroot}%{_datadir}/mime/packages/%{name}.xml

for size in 16x16 32x32 128x128 256x256 ; do
    install -d %{buildroot}%{_datadir}/icons/hicolor/$size/apps
    install -m 644 bin/radium_${size}*.png \
        %{buildroot}%{_datadir}/icons/hicolor/$size/apps/%{name}.png
done

%files
%license COPYING
%doc README Changelog
%{_bindir}/%{name}
%{_libexecdir}/%{name}/
%{_datadir}/applications/%{name}.desktop
%{_datadir}/mime/packages/%{name}.xml
%{_datadir}/icons/hicolor/*/apps/%{name}.png

%changelog
* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 8.4.55-1
- Rewrite from scratch: the old spec (Qt4/Python2-era, pinned to a 2018
  master commit) no longer matched upstream, which moved to Qt6 and a
  very different vendored/bundled build system years ago.
- Pin to upstream release tag 8.4.55, build with FULL_VERSION=1 (as
  requested by upstream for distro packages), use the system libxcb, and
  disable the Pd/Pd2 features to avoid bundling libpd and a patched
  Tcl/Tk (see the comments at the top of this file for what is still
  bundled and why: Python 2.7 and Faust are hard upstream requirements,
  GC/FluidSynth/QScintilla unbundling is deferred to a follow-up once a
  real build confirms the needed source patches).
- Add radium-skip-libpd-bundling.patch so disabling INCLUDE_PDDEV/
  INCLUDE_PD2DEV actually skips building libpd/libpds instead of just
  omitting them from the final link.

* Mon Oct 15 2018 Yann Collette <ycollette.nospam@free.fr> - 3.3.2
- update for Fedora 29

* Sat Jun 06 2015 Yann Collette <ycollette.nospam@free.fr> - 3.3.2
- Initial build
