# Status: active
# Tag: Effect, Synthesizer
# Type: Standalone
# Category: Effect, Synthesizer

Name: qscapes
Version: 1.0.0
Release: 1%{?dist}
Summary: Ambient Soundscape Synthesizer & Spectral Drone Engine
License: GPL-2.0-or-later
URL: https://github.com/robw-nl/QScapes
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/robw-nl/QScapes/archive/refs/tags/QScapes_%{version}.tar.gz

BuildRequires: gcc
BuildRequires: (ffmpeg-free-devel or ffmpeg-devel)
BuildRequires: gtk4-devel
BuildRequires: fftw-devel
BuildRequires: libsndfile-devel
BuildRequires: pkgconfig(jack)

%description
QScapes is a standalone, Linux-only soundscape synthesizer and spectral drone engine built for guitarists,
composers, and ambient music lovers. Drop in any audio clip—a single guitar chord, a piano note, a full
song, or a (live) recording—and QScapes stretches it into a lush, living musical bed tuned to your exact
key and scale.
QScapes has 2 stretched layers and 2 real-time top layers that optionally feed back into the base layers.
All layers support file loading, and the top layers additionally have a wide range of digital effects.

%prep
%autosetup -n QScapes-QScapes_%{version}
%build

%set_build_flags

gcc *.c -I. $CFLAGS $LDFLAGS `pkg-config --cflags --libs gtk4 sndfile fftw3 jack` -lm -o qscapes

%install

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 qscapes %{buildroot}/%{_bindir}/
%files
%doc README.md
%license LICENSE
%{_bindir}/*

%changelog
* Wed Dec 02 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- initial version of the spec
