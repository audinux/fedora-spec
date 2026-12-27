# Status: active
# Tag: Tracker, Jack, Alsa
# Type: Standalone
# Category: Audio, Sequencer

%global debug_package %{nil}

Name: aamp
Version: 3.1.0
Release: 1%{?dist}
Summary: aamp (An Accurate Module Player) is a portable module player built around custom accurate replayers with a strong focus on correctness in every aspect
License: MPL-2.0
URL: https://github.com/mburetorp/aamp
ExclusiveArch: x86_64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/mburetorp/aamp/archive/refs/tags/release-%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: bam
BuildRequires: SDL3-devel
BuildRequires: freetype-devel
BuildRequires: libglvnd-devel
BuildRequires: vulkan-headers
BuildRequires: vulkan-loader-devel
BuildRequires: portaudio-devel
BuildRequires: libatomic
BuildRequires: desktop-file-utils

Requires: libatomic

%description
aamp (An Accurate Module Player) is a portable module player built around custom accurate replayers and a
custom high-framerate user interface. With a strong focus on correctness in every aspect, it aims to bring
the best possible experience for playing your favorite tunes. It primarily supports classic PC tracker
formats, as well as Amiga MOD files in various flavors.

%prep
%autosetup -n %{name}-release-%{version}

%build

export CFLAGS="-fno-lto"
export CXXFLAGS="-fno-lto"
export LDFLAGS="-fno-lto"

bam -v config=release option="arch:sse4"

%install

ls -lR .bam

install -m755 -d %{buildroot}/%{_bindir}/
cp .bam/nix/release/exe/aamp %{buildroot}/%{_bindir}/
cp .bam/nix/release/exe/aamp-cli %{buildroot}/%{_bindir}/
cp .bam/nix/release/exe/shadercompiler %{buildroot}/%{_bindir}/

# Install icon
install -m 755 -d %{buildroot}/%{_datadir}/pixmaps/
install -m 644 source/data/app/icon.ico %{buildroot}/%{_datadir}/pixmaps/%{name}.ico

install -m 755 -d %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/
install -m 644 source/data/app/icon.svg %{buildroot}/%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg

# Write desktop files
install -m 755 -d %{buildroot}/%{_datadir}/applications/

cat > %{buildroot}/%{_datadir}/applications/%{name}.desktop <<EOF
[Desktop Entry]
Name=%{name}
Exec=%{name}
Icon=%{name}
Comment=aamp (An Accurate Module Player) is a portable module player built around custom accurate replayers with a strong focus on correctness in every aspect
Terminal=false
Type=Application
Categories=AudioVideo;Audio;Music;
EOF

desktop-file-install                         \
  --delete-original                          \
  --dir=%{buildroot}/%{_datadir}/applications \
  %{buildroot}/%{_datadir}/applications/%{name}.desktop

%check
desktop-file-validate %{buildroot}/%{_datadir}/applications/%{name}.desktop

%files
%doc README.md CHANGELOG.md
%license LICENSE
%{_bindir}/*
%{_datadir}/pixmaps/*
%{_datadir}/applications/*
%{_datadir}/icons/hicolor/scalable/apps/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 3.1.0-1
- update to 3.1.0-1

* Fri Dec 18 2026 Yann Collette <ycollette.nospam@free.fr> - 3.0.0-1
- initial version of the spec
