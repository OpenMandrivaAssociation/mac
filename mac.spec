%define	oname	MAC
%define _version 1122

%define	major	13
%define	libname	%mklibname %{name} %{major}

Summary:	APE codec and decompressor
Name:	mac
Version:	11.22
Release:	1
License:	BSD
Group:	Sound/Utilities
Url:		https://www.monkeysaudio.com/index.html
Source0:	https://monkeysaudio.com/files/%{oname}_%{_version}_SDK.zip
BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	unzip

%description
Monkey’s Audio is a fast and easy way to compress digital music. Unlike
traditional methods such as mp3, ogg, or wma that permanently discard quality
to save space, Monkey’s Audio only makes perfect, bit-for-bit copies of your
music. This package contains the codec  and decompressor executable.

%files
%doc README
%license License.txt
%{_bindir}/%{name}

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Library for Monkey's Audio Codec
Group:	System/Libraries
Conflicts:	%{name} < %{version}-%{release}

%description -n %{libname}
Monkey’s Audio is a fast and easy way to compress digital music.
This package contains the main library for  Monkey's Audio Codec.

%files -n %{libname}
%{_libdir}/lib%{oname}.so.13

#-----------------------------------------------------------------------------

%package devel
Summary:	Development files for APE
Group:	Development/C
Requires:	%{libname} = %{version}-%{release}
Provides:	%{oname}-devel = %{version}-%{release}

%description devel
Development files for Monkey's Audio Codec and decompressor.

%files devel
%dir %{_includedir}/%{oname}
%{_includedir}/%{oname}/*.h
%{_libdir}/lib%{oname}.so

#-----------------------------------------------------------------------------

%prep
%autosetup -p1 -c

# Fix README file
tr -d '\r' <Readme.txt >README
iconv -f iso8859-1 -t utf-8 README > README.conv && mv -f README.conv README


%build
%cmake \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_C_FLAGS="%{optflags}" \
    -DCMAKE_CXX_FLAGS="%{optflags}" \
	-DBUILD_SHARED=ON \
	-DBUILD_UTIL=ON \
	-G Ninja

%ninja_build


%install
pushd build
	%ninja_install
popd
